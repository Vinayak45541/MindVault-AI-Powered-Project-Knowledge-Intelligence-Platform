import { useParams } from "react-router-dom";
import { useEffect,useState } from "react";
import EmployeeCard from "../components/EmployeeCard";

function Dashboard(){

const { projectId }=useParams();

const[modules,setModules]=useState([]);
const[timeline,setTimeline]=useState(null);
const[summary,setSummary]=useState(null);
const[profile,setProfile]=useState(null);

const[question,setQuestion]=useState("");
const[messages,setMessages]=useState([]);

const[chatWidth,setChatWidth]=useState(320);
const[dragging,setDragging]=useState(false);

const API_BASE="http://127.0.0.1:8000";

const quickPrompts=[
"Show risky modules",
"Summarize project progress",
"Which module is delayed?",
"Show recent decisions"
];

/* ================= FETCH ================= */

useEffect(()=>{
fetchModules();
fetchTimeline();
fetchSummary();
fetchProfile();
},[projectId]);

async function fetchModules(){
try{
const res=await fetch(`${API_BASE}/modules/${projectId}`);
setModules(await res.json());
}catch(err){
console.error(err);
}
}

async function fetchTimeline(){
try{
const res=await fetch(`${API_BASE}/timeline/${projectId}`);
setTimeline(await res.json());
}catch(err){
console.error(err);
}
}

async function fetchSummary(){
try{
const res=await fetch(`${API_BASE}/dashboard/${projectId}`);
setSummary(await res.json());
}catch(err){
console.error(err);
}
}

async function fetchProfile(){
try{
const res=await fetch(`${API_BASE}/profile/${projectId}`);
setProfile(await res.json());
}catch(err){
console.error(err);
}
}

/* ================= CHAT ================= */

async function askAssistant(){

if(!question.trim())return;

const userMsg={
role:"user",
text:question
};

setMessages(prev=>[...prev,userMsg]);
setQuestion("");

try{

const res=await fetch(
`${API_BASE}/chat`,
{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
question:question,
project_id:projectId
})
}
);

const data=await res.json();

setMessages(prev=>[
...prev,
{
role:"ai",
text:data.response||"No response"
}
]);

}catch(err){
console.error(err);
}

}

/* ================= RESIZE ================= */

function startDrag(){
setDragging(true);
}

function stopDrag(){
setDragging(false);
}

function onDrag(e){

if(!dragging)return;

const width=
window.innerWidth-e.clientX;

if(width>260&&width<600){
setChatWidth(width);
}

}

useEffect(()=>{

window.addEventListener("mousemove",onDrag);
window.addEventListener("mouseup",stopDrag);

return()=>{

window.removeEventListener("mousemove",onDrag);
window.removeEventListener("mouseup",stopDrag);

};

},[dragging]);

/* ================= PLACEHOLDER ROTATION ================= */

useEffect(()=>{

let i=0;

const interval=setInterval(()=>{

const input=
document.getElementById("chatInput");

if(input&&!question){

input.placeholder=
quickPrompts[i];

i=(i+1)%quickPrompts.length;

}

},5000);

return()=>clearInterval(interval);

},[question]);

/* ================= RENDER ================= */

return(

<div className="dashboard-wrapper">

<div className="dashboard-main">

{/* SUMMARY */}

{summary&&(

<div className="summary-card">

<h1>{summary.project_name}</h1>

<div className="summary-grid">

<div>
<p>Client: {summary.client||"N/A"}</p>
<p>Owner: {summary.owner||"N/A"}</p>
<p>
Duration:
{Math.ceil(summary.duration_days/30)} months
</p>
</div>

{timeline&&(

<div>

<p>
Planned ({timeline.planned_progress}%)
</p>

<div className="progress-bar-large">
<div
className="planned-bar"
style={{
width:`${timeline.planned_progress}%`
}}
/>
</div>

<p>
Actual ({timeline.actual_progress}%)
</p>

<div className="progress-bar-large">
<div
className="actual-bar"
style={{
width:`${timeline.actual_progress}%`
}}
/>
</div>

</div>

)}

{timeline&&(

<div>
<p>Start: {timeline.start_date}</p>
<p>Deadline: {timeline.deadline}</p>
</div>

)}

</div>

<p className="status-text">
Status:
<b>{summary.overall_status}</b>
</p>

</div>

)}

{/* ================= PROJECT OVERVIEW ================= */}

{profile&&(

<div className="project-profile">

<h2>Project Overview</h2>

<p>
<b>Goal:</b> {profile.goal}
</p>

<p>
<b>Objective:</b> {profile.objective}
</p>

<p>
<b>Working:</b> {profile.working}
</p>

<div className="highlights">

<b>Key Highlights:</b>

<ul>

{profile.highlights
?.split(".")
.map((h,i)=>(

h.trim()&&
<li key={i}>
{h.trim()}
</li>

))}

</ul>

</div>

</div>

)}

{/* MODULES */}

<h2>Modules</h2>

<div className="card-grid">

{modules.map(m=>(

<EmployeeCard
key={m.module_id}
module={m}
projectId={projectId}
/>

))}

</div>

</div>

{/* CHAT PANEL */}

<div
className="assistant-panel"
style={{
width:`${chatWidth}px`
}}
>

<div
className="drag-handle"
onMouseDown={startDrag}
/>

<div className="chat-history">

{messages.map((m,i)=>(

<div
key={i}
className={
m.role==="user"
?"chat-user"
:"chat-ai"
}
>

{m.text}

</div>

))}

</div>

<input
id="chatInput"
type="text"
value={question}
onChange={e=>setQuestion(e.target.value)}
/>

<button onClick={askAssistant}>
Send
</button>

</div>

</div>

);

}

export default Dashboard;