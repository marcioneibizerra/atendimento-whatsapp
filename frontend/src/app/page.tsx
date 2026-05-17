import { Sidebar } from '@/components/Sidebar'

import { ChatWindow } from '@/components/ChatWindow'
import Link from 'next/link'
import { api } from '@/services/api'

export default function Home() {

  return (

  <div className="p-10"> 
  
    <h1 className="text-3xl font-bold"> 
      Painel WhatsApp 
    </h1>
    
    <div className="mt-6 space-y-4">
    
      <Link href="/atendimento">
        Atendimento Humano
    
    </Link>
  
    </div>
  
  </div>
  )
}
