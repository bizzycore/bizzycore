"""Customer-side, inactive by default. POSIX. No installer, scheduler, telemetry or AI."""
import argparse,datetime as dt,hashlib,json,os,re,sys,time,urllib.request,fcntl
from pathlib import Path
from io import BytesIO
from openpyxl import load_workbook
NAME='bizzycore~keep-my-columns'
def require(ok,msg):
    if not ok:raise ValueError(msg)
def ident(s):
    require(isinstance(s,str) and re.fullmatch('[a-zA-Z0-9_-]{1,80}',s),'Invalid identifier')
    return s
def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
class BlockRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args):raise ValueError('Redirect blocked')
class Apify:
    def request(self,path,data=None,binary=False):
        token=os.environ.get('APIFY_TOKEN')
        require(token,'Set a scoped token in your secret manager')
        url='https://api.apify.com/v2/'+path
        req=urllib.request.Request(url,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'})
        req.add_unredirected_header('Authorization','Bearer '+token)
        with urllib.request.build_opener(BlockRedirect()).open(req,timeout=35) as r:
            out=r.read(12000001)
        require(len(out)<=12000000,'Result too large. Inspect the original run.')
        return out if binary else json.loads(out)
    def validate(self, now=None):
        actor = self.request('actors/' + NAME)['data']
        now = now or dt.datetime.now(dt.timezone.utc)
        message = 'Review current Actor pricing and settings before authorizing a run.'
        history = []
        for price in actor['pricingInfos']:
            effective = dt.datetime.fromisoformat(price['startedAt'].replace('Z', '+00:00'))
            require(effective.utcoffset() is not None, message)
            if effective <= now:
                history.append((effective, price))
        require(history, message)
        effective = max(t for t, _ in history)
        current = [price for t, price in history if t == effective]
        require(len(current) == 1, message)
        price = current[0]
        usage_paid_by_user = price.get('isPPEPlatformUsagePaidByUser')
        require(price['pricingModel'] == 'PAY_PER_EVENT' and
                (usage_paid_by_user is None or usage_paid_by_user is False), message)
        events = price['pricingPerEvent']['actorChargeEvents']
        event = events.get('apify-default-dataset-item', {})
        charge = event.get('eventPriceUsd')
        require(actor['id'] == 'Df2Z45YNMz05Ql9aF' and len(events) == 1 and
                type(charge) in (int, float) and charge == 1 and event.get('isOneTimeEvent') is True and
                not event.get('eventTieredPricingUsd') and
                actor['actorPermissionLevel'] == 'LIMITED_PERMISSIONS' and
                not actor['defaultRunOptions']['restartOnError'], message)
    def start(self,d):
        path = 'actors/' + NAME + '/runs?maxTotalChargeUsd=1&timeout=120&memory=512&restartOnError=false'
        return ident(self.request(path, d)['data']['id'])
    def result(self,run):
        a=self.request('actor-runs/'+ident(run))['data']
        require(a['actId']=='Df2Z45YNMz05Ql9aF','Wrong Actor')
        if a['status'] in ('READY','RUNNING','TIMING-OUT','ABORTING'):return None
        require(a['status']=='SUCCEEDED','Run failed. Review before authorizing another.')
        base='key-value-stores/'+ident(a['defaultKeyValueStoreId'])+'/records/'
        return self.request(base+'OUTPUT'),self.request(base+'RECONCILED.xlsx',binary=True)
def tick(folder,profile,data,client=None,approve=False,now=None,limit=0):
    now=now or int(time.time())
    os.umask(0o077)
    home=Path(folder)/ident(profile)
    home.mkdir(exist_ok=True,parents=True,mode=0o700)
    require(not home.is_symlink() and home.stat().st_uid==os.getuid() and not home.stat().st_mode&0o077,'Private profile directory required')
    state=home/'state.json'
    with (home/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        s=json.loads(state.read_text()) if state.exists() else {}
        def save():
            tmp=home/'new.tmp';tmp.write_text(json.dumps(s));tmp.replace(state)
        for p in home.glob('report-*.xlsx'):
            if now-p.stat().st_mtime>7*86400:p.unlink()
        if s.get('expires',now+1)<=now:
            s.pop('rows',None);s.pop('expires',None);save()
        if data is not None and approve:
            require(not s,'Seed only a fresh profile')
        if data is None:return dict(status='cleanup',snapshot='rows' in s)
        keys=data['keys'];manual=data['protected'];rows=data['current']
        require(all(isinstance(v,list) and v for v in (keys,manual,rows)) and len(rows)<=5000,'Supply keys, protected and 1–5000 rows')
        require(all(isinstance(k,str) and k.strip() for k in keys+manual) and len(set(keys+manual))==len(keys+manual),'Separate unique keys and protected fields')
        require(all(isinstance(r,dict) for r in rows),'Use flat records')
        ids=[tuple(r.get(k) for k in keys) for r in rows]
        require(all(isinstance(v,str) and v and v.strip()==v for k in ids for v in k) and len(set(ids))==len(ids),'Missing or duplicate key. No submission.')
        mode=data.get('catalogAlerts',False)
        require(type(mode)==bool,'Use boolean catalogAlerts')
        schema=digest([keys,manual,mode])
        require(s.get('schema',schema)==schema,'Use a different profile for changed columns')
        h=digest(sorted(rows,key=lambda r:tuple(r[k] for k in keys)))
        pending=s.get('pending')
        if pending:
            require(h==pending['hash'] and pending.get('run'),'Unresolved submission. Inspect run history. Never resubmit blindly.')
        elif h==s.get('last') and 'rows' in s:return dict(status='unchanged')
        if not pending and not s.get('rows'):
            require(approve and all(any(k in r for r in rows) for k in manual),'Seed with approved rows and manual columns using --seed')
            s.update(schema=schema,rows=rows,last=h,expires=now+14*86400);save()
            return dict(status='seeded')
        d=dict(prior=s.get('rows'),current=rows,keys=keys,protected=manual,catalogAlerts=mode)
        require(client is not None,'Dry run. A change requires explicit authorization.')
        if not pending:
            require(len(json.dumps(d).encode())<=9000000,'Split the export first')
            require(not s.get('attempt') or now-s['attempt']>=86400,'24 hour cap')
            require(type(limit)==int and 1<=limit<=31,'Set a cumulative USD limit from 1 to 31')
            require(s.get('reserved',0)<limit,'Cumulative start limit reached')
            client.validate()
            s['reserved']=s.get('reserved',0)+1
            s.update(pending=dict(hash=h),attempt=now);save()
            s['pending']['run']=client.start(d);save()
        run=ident(s['pending']['run'])
        result=client.result(run)
        if result is None:return dict(status='waiting',run=run)
        summary,raw=result
        path=home/('report-'+run+'.xlsx')
        import zipfile
        with zipfile.ZipFile(BytesIO(raw)) as z:
            require(sum(i.file_size for i in z.infolist())<=50000000,'Inspect large workbook in Console')
            require(not any('vbaproject' in n.lower() or 'externallinks' in n.lower() for n in z.namelist()),'Unexpected active content')
        require(all(type(summary.get(k))==int and summary[k]>=0 for k in ['current','matched','added','reviewRows','protectedConflicts','increases','currencyChanges','restocks','stockouts']),'Invalid result counts')
        if not path.exists():
            tmp=home/'result.tmp';tmp.write_bytes(raw);tmp.replace(path)
        if any(summary[k] for k in ('reviewRows','protectedConflicts','currencyChanges')):
            return dict(status='hold',run=run,summary=summary)
        w=load_workbook(BytesIO(raw),read_only=True,keep_links=False)
        try:
            it=w['Master'].values;header=next(it)
            master=[dict(zip(header,r)) for r in it]
            require(len(master)==len(ids)==summary['current'] and {tuple(r[k] for k in keys) for r in master}==set(ids),'Output mismatch')
        finally:w.close()
        s.update(rows=master,last=h,expires=now+14*86400)
        del s['pending'];save()
        return dict(status='complete',run=run,summary=summary)
def read_csv(path,keys,protected,seed):
    import csv
    require(Path(path).stat().st_size<9000000,'Split large exports')
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        cols=reader.fieldnames or []
        require(len(cols)==len(set(cols)) and all(c.strip()==c and c and c[0] not in '=+-@' for c in cols),'Duplicate or invalid column')
        require(set(keys+['price','currency','available']+(protected if seed else []))<=set(cols),'Missing header')
        require(not set(protected)&set(['price','currency','available']+keys),'Invalid protected columns')
        rows=[]
        for r in reader:
            require(len(rows)<5000 and None not in r and all(isinstance(v,str) and not v.lstrip().startswith(('=','+','-','@')) for v in r.values()),'Malformed, oversized or formula-like CSV')
            require(re.fullmatch(r'[0-9]+(?:[.][0-9]{1,2})?',r['price']) and re.fullmatch('[A-Z]{3}',r['currency']),'Use nonnegative two-place prices and ISO currency')
            require(r['available'].lower() in ('true','false'),'Use true or false')
            r['available']=r['available'].lower()=='true'
            if not seed:
                for k in protected:r.pop(k,None)
            rows.append(r)
    return dict(current=rows,keys=keys,protected=protected,catalogAlerts=True)

def route(result):
    s=result.get('summary')
    if not s:return result
    out={'status':result['status'],'run':result['run']}
    out['route']='review' if result['status']=='hold' else 'purchasing' if s['stockouts'] or s['increases'] else 'replenishment' if s['restocks'] else 'archive'
    out['summary']={k:s[k] for k in ('matched','added','reviewRows','protectedConflicts','increases','currencyChanges','restocks','stockouts')}
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('profile')
    p.add_argument('--keys',default='sku')
    p.add_argument('--protect',default='contractCost,buyerNote')
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument('--seed')
    group.add_argument('--current')
    group.add_argument('--cleanup',action='store_true')
    p.add_argument('--allow-paid',action='store_true')
    p.add_argument('--total-usd',type=int,default=0)
    args=p.parse_args()
    try:
        folder=Path.home()/'.supplier-check'
        data=None if args.cleanup else read_csv(args.seed or args.current,args.keys.split(','),args.protect.split(','),bool(args.seed))
        if args.allow_paid:require(args.current and 1<=args.total_usd<=31,'Authorize a current file and a cumulative budget')
        result=tick(folder,args.profile,data,Apify() if args.allow_paid else None,bool(args.seed),limit=args.total_usd)
        print(json.dumps(route(result)))
    except Exception as e:
        print('Stopped.',str(e) if type(e)==ValueError else type(e).__name__,file=sys.stderr)
        sys.exit(1)
