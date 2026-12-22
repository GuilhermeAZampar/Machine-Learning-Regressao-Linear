import { useState } from 'react'
import './App.css'

function App() {
  const [tamanho_m2, setTamanho] = useState("")
  const[quartos,setQuartos]=useState("")
  const[preco,setPreco]=useState(null)
  async function calcular_preco(e){
    e.preventDefault()
   const response=  await fetch("http://127.0.0.1:8000/prever",{
     method:"POST",
     headers:{
       "Content-type":'application/json'
     },
     body:JSON.stringify({tamanho_m2:Number(tamanho_m2),quartos:Number(quartos)})
   })
    if (!response.ok){
      throw new Error("Erro ao calcular preço")
    }

    const data= await response.json()
    setPreco(data.preco_estimado_mil)

  }

  return (
    <>
      <h1>Sistema de calcular preço de casas via Machine learning</h1>
      <p className="descricao">
  Informe a metragem e o número de quartos para estimar o valor do imóvel.
  Os dados são enviados para uma API em FastAPI com um modelo de Machine Learning de Regressão Linear treinado em Python.
</p>
      <form onSubmit={calcular_preco}>
        <input type={"number"} placeholder={"Digite o tamanho da casa"} onChange={(e)=>{setTamanho(e.target.value)}}/>
        <input type={"number"} placeholder={"Digite o número de quartos"} onChange={(e)=>{setQuartos(e.target.value)}}/>
        <button type={"submit"}>Calcular Preço</button>
      </form>
      {preco !== null &&(
          <p>Preço estimado : {preco}</p>
      )}

    </>
  )
}

export default App
