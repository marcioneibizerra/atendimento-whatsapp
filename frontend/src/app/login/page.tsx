'use client'

import { useState } from 'react'

import { api } from '@/services/api'

import { Button } from '@/components/ui/button'

import { Input } from '@/components/ui/input'

export default function LoginPage() {

  const [email, setEmail] = useState('')

  const [senha, setSenha] = useState('')

  async function login() {

    const response = await api.post('/auth/login', {
      email,
      senha
    })

    localStorage.setItem(
      'token',
      response.data.token
    )

    window.location.href = '/'
  }

  return (

    <main className="h-screen flex items-center justify-center bg-gray-100">

      <div className="bg-white p-8 rounded-2xl shadow-xl w-full max-w-md">

        <h1 className="text-2xl font-bold mb-6">
          Login
        </h1>

        <div className="space-y-4">

          <Input
            placeholder="Email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <Input
            type="password"
            placeholder="Senha"
            value={senha}
            onChange={(e) => setSenha(e.target.value)}
          />

          <Button
            className="w-full"
            onClick={login}
          >
            Entrar
          </Button>
        </div>
      </div>
    </main>
  )
}