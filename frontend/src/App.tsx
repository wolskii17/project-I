import { BrowserRouter, Routes, Route } from "react-router-dom"
import Home from "./screens/Home"
import ChatInterface from "./screens/ChatInterface"

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/chat-interface" element={<ChatInterface />} />
      </Routes>
    </BrowserRouter>
  )
}
