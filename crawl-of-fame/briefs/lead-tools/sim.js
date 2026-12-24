// sim.js <script>: runs a relay script with stand-in agents (first leg of each step hands over once) and prints the calls
const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8').replace(/^export const meta/m,'const meta')
const calls=[];let left=0
async function agent(p,o){const m=p.match(/__[A-Z]+__/g);calls.push(`${o.phase} | ${o.label} | ${o.effort} | ${p.length}${m?' LEFTOVER '+[...new Set(m)]:''}`)
 if(o.schema.properties.all_done)return{all_done:true,output:'ALL DONE'}
 const w='waiting'in o.schema.properties?!/leg 2/.test(o.label):undefined
 if(o.schema.properties.findings)return{findings:w?[]:[{title:'t '+o.label,where:'w',what_happens:'x',evidence:'e',rank:'wrong'}],waiting:w,runs:w?['r1']:[]}
 return{done:!w,summary:'S',commits:'C',tests:'T',open_points:'O',shared_changes:'-',fixed:'F',refuted:'-',waiting:w,runs:w?['tests','tour']:[]}}
const parallel=t=>Promise.all(t.map(f=>f().catch(e=>{console.log('THREW',e.message);return null})))
new(Object.getPrototypeOf(async function(){}).constructor)('agent','parallel','pipeline','phase','log','args','budget','workflow',src)(agent,parallel,null,()=>{},m=>calls.push('  log: '+m)).then(r=>{console.log(calls.join('\n'));console.log('result',Object.keys(r),'findings',r.findings&&r.findings.length)},e=>console.log('FAILED',e))
