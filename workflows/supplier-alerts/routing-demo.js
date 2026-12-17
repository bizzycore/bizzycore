// Free, offline supplier alerts demo. Run with node routing-demo.js
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const workflow = JSON.parse(fs.readFileSync(path.join(__dirname,'n8n-stock-alerts.json'),'utf8'));
const [trigger,sample,router] = workflow.nodes;
assert.equal(workflow.active,false);
assert.equal(trigger.type,'n8n-nodes-base.manualTrigger');
assert.equal(workflow.connections[trigger.name].main[0][0].node,sample.name);
assert.equal(workflow.connections[sample.name].main[0][0].node,router.name);
// Run the local reviewed code nodes in an isolated context with synthetic input only.
const vm = require('node:vm');
function run(node,items=[]) {
  return vm.runInNewContext('(function(){'+node.parameters.jsCode+'})()',{$input:{all:()=>items}},{timeout:500});
}
const cases = run(sample);
assert.deepEqual(Array.from(run(router,cases),x=>x.json.route),['review','purchasing','replenishment','archive']);
assert.throws(()=>run(router,[{json:{}}]));
assert.throws(()=>run(router,[{json:{...cases[0].json,stockouts:-1}}]));
for (const item of run(router,cases.map(x=>({json:{...x.json,privateNote:'omit'}})))) {
  assert(!('privateNote' in item.json));
  console.log(item.json.route);
}
