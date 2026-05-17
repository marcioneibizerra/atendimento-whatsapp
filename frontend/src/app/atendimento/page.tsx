'use client'

import { useEffect, useRef, useState } from 'react'

import { Send } from 'lucide-react'

import { api } from '@/services/api'

export default function AtendimentoPage() {

  useEffect(() => { console.log('USE EFFECT EXECUTOU') }, [])

  console.log('API URL:', api.defaults.baseURL)

  const [contatos, setContatos] = useState<any[]>([])

  const [mensagens, setMensagens] = useState<any[]>([])

  const [contatoSelecionado, setContatoSelecionado] =
    useState<any>(null)

  const [mensagem, setMensagem] =
    useState('')

  const messagesEndRef = useRef<any>(null)

  // Carregar contatos humanos
  const carregarContatos = async () => {

    try {


      console.log('CHAMOU API')


      const response =
        await api.get('/contatos/humanos')
        console.log(response.data)
      setContatos(response.data)


    } catch (err: any) {

      console.log('ERRO COMPLETO:')

      console.log(err)

      console.log(err.response)

      console.log(err.message)
    }

  }
  //finalizar atendimento
  const finalizarAtendimento = async () => {

        if (!contatoSelecionado)
        return

        try {

        await api.post('/humano/finalizar', {

            telefone:
            contatoSelecionado.telefone
        })

        setContatoSelecionado(null)

        carregarContatos()

        } catch (err) {

            console.error(err)
        }
    }

  // Carregar mensagens
  const carregarMensagens = async (
    telefone: string
  ) => {

    try {

      const response =
        await api.get(`/mensagens/${telefone}`)

        const ordenadas = response.data.sort(
            (a: any, b: any) => a.id - b.id
        )

        setMensagens(ordenadas)

    } catch (err) {

      console.error(err)
    }
  }

  // Enviar mensagem

    const enviarMensagem = async () => {

    if (!mensagem || !contatoSelecionado)
        return

    try {

            const texto = mensagem

            setMensagem('')

            await api.post('/mensagens/enviar', {

                telefone:
                    contatoSelecionado.telefone,

                mensagem: texto
            })



        // RECARREGA CHAT
        carregarMensagens(
        contatoSelecionado.telefone
        )

        } catch (err) {

            console.error(err)
        }
    }


  // Polling contatos
  useEffect(() => {

    carregarContatos()

    const interval =
      setInterval(
        carregarContatos,
        5000
      )

    return () =>
      clearInterval(interval)

  }, [])

  // Polling mensagens
  useEffect(() => {

    if (!contatoSelecionado)
      return

    carregarMensagens(
      contatoSelecionado.telefone
    )

    const interval =
      setInterval(() => {

        carregarMensagens(
          contatoSelecionado.telefone
        )

      }, 3000)

    return () =>
      clearInterval(interval)

  }, [contatoSelecionado])

  useEffect(() => {
    
        messagesEndRef.current?.scrollIntoView(
            { 
                behavior: 'smooth' 
            }
        ) 
    }, [mensagens])

  return (

    <div className="flex h-screen bg-gray-100">

      {/* Sidebar */}

      <div className="w-80 bg-white border-r overflow-y-auto">

        <div className="p-4 border-b font-bold text-xl">
          Atendimento Humano
        </div>

        {contatos.map((contato: any) => (

          <div
            key={contato.telefone}

            onClick={() =>
              setContatoSelecionado(contato)
            }

            className="p-4 border-b cursor-pointer hover:bg-gray-100">

            <div className="font-semibold">
              {contato.nome || 'Sem nome'}
            </div>

            <div className="text-sm text-gray-500">
              {contato.telefone}
            </div>

          </div>

        ))}

      </div>

      {/* Chat */}

      <div className="flex-1 flex flex-col">

        {/* Header */}

        <div className="bg-white p-4 border-b flex justify-between items-center">

            <div>
                {contatoSelecionado
                ? contatoSelecionado.nome
                : 'Selecione uma conversa'}
            </div>

        {contatoSelecionado && (

            <button
            onClick={finalizarAtendimento}

            className="bg-red-500 text-white px-4 py-2 rounded">
                Encerrar
            </button>

        )}

        </div>

        {/* Mensagens */}

        <div className="flex-1 overflow-y-auto p-4 space-y-3">

          {mensagens.map((msg, index) => (

            <div
              key={msg.id}

              className={`
                max-w-[70%]
                p-3
                rounded-lg
                ${
                  msg.direcao === 'saida'
                    ? 'ml-auto bg-green-500 text-white'
                    : 'bg-white'
                }
              `}
            >

              {msg.mensagem}

            </div>
            
          ))}
            <div ref={messagesEndRef} />
        </div>

        {/* Input */}

        {contatoSelecionado && (

          <div className="p-4 bg-white border-t flex gap-2">

            <input
              value={mensagem}

              onChange={(e) =>
                setMensagem(e.target.value)
              }

              onKeyDown={(e) => {

                if (e.key === 'Enter')
                  enviarMensagem()
              }}

              placeholder="Digite uma mensagem..."

              className="flex-1 border rounded-lg px-4 py-2"/>

            <button
              onClick={enviarMensagem}

              className="bg-green-500 text-white p-3 rounded-lg">

              <Send size={18} />

            </button>

          </div>

        )}

      </div>

    </div>
  )

  return (
    <div>
      TESTE FRONTEND
    </div>
  )

  console.log(contatos)
}