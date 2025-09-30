import React, { useState } from 'react'


export default function App(){
const [cep, setCep] = useState('')
const [result, setResult] = useState(null)
const [error, setError] = useState(null)
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
}