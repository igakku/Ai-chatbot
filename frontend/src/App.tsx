import React, { useState } from 'react'
import axios from 'axios'

export default function App(){
  const [q, setQ] = useState('')
  const [res, setRes] = useState<any>(null)
  const [loading, setLoading] = useState(false)

  const ask = async () =>{
    setLoading(true)
    try{
      const r = await axios.post('/api/ask', { question: q })
      setRes(r.data)
    }catch(e:any){
      alert(e?.response?.data?.detail || e.message)
    }finally{
      setLoading(false)
    }
  }

  return (
    <div style={{padding:20, fontFamily:'system-ui, sans-serif', maxWidth:900, margin:'0 auto'}}>
      <h1 style={{fontSize:24}}>AI Data Agent</h1>
      <textarea value={q} onChange={e=>setQ(e.target.value)} style={{width:'100%', height:120}} placeholder="Ask a business question (e.g. total sales by month)"/>
      <div style={{marginTop:10}}>
        <button onClick={ask} disabled={loading} style={{padding:'8px 12px'}}>Ask</button>
      </div>

      {res && (
        <div style={{marginTop:20}}>
          <h2>Answer</h2>
          <div style={{whiteSpace:'pre-wrap'}}>{res.answer}</div>
          <h3 style={{marginTop:12}}>Sample table</h3>
          <pre style={{background:'#f3f3f3', padding:10}}>{JSON.stringify(res.table, null, 2)}</pre>
          {res.chart_paths && res.chart_paths.map((p:string)=> (
            <div key={p}><img src={p} alt="chart" style={{maxWidth:'100%'}}/></div>
          ))}
        </div>
      )}
    </div>
  )
}
