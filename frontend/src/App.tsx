import { BrowserRouter, Routes, Route } from "react-router-dom"
import Home from "./screens/Home"
import ChatInterface from "./screens/ChatInterface"
import { StoreProvider } from "./store"

export default function App() {
  return (
    // The store sits above the router so a running question survives a screen change.
    <StoreProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/chat-interface" element={<ChatInterface />} />
        </Routes>
      </BrowserRouter>
    </StoreProvider>
  )
}
