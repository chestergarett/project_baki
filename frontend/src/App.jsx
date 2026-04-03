import { useState, useRef, useEffect } from 'react'
import ReactMarkdown from 'react-markdown'

function App() {
  const [messages, setMessages] = useState([
    { role: 'ai', content: "I am Baki. I handle your physical metrics, fight analysis, and nutrition. What's the protocol for today?" }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    const newHistory = [...messages, userMessage];
    setMessages(newHistory);
    setInput('');
    setIsLoading(true);

    try {
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: 'user_123', // Hardcoded for Phase 1
          message: userMessage.content,
          history: messages.map(m => ({ role: m.role === 'ai' ? 'model' : 'user', content: m.content }))
        })
      });

      if (!response.ok) {
        throw new Error("Failed to reach core API.");
      }

      const data = await response.json();
      setMessages([...newHistory, { role: 'ai', content: data.response }]);

    } catch (error) {
      console.error(error);
      setMessages([...newHistory, { role: 'ai', content: "**Error**: Unable to connect to Baki's backend servers. Make sure the FastAPI server is running." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>B A K I</h1>
        <div className="header-status">
          <div className="glow-dot"></div>
          {isLoading ? 'ANALYZING...' : 'ONLINE'}
        </div>
      </header>

      <main className="chat-container">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.role === 'ai' ? (
              <div className="markdown-content">
                <ReactMarkdown>{msg.content}</ReactMarkdown>
              </div>
            ) : (
              <p>{msg.content}</p>
            )}
          </div>
        ))}
        {isLoading && (
          <div className="message ai">
            <p>...</p>
          </div>
        )}
        <div ref={messagesEndRef} />
      </main>

      <form className="input-area" onSubmit={(e) => { e.preventDefault(); handleSend(); }}>
        <input 
          type="text" 
          placeholder="Ask for handstand progressions, log a meal, or upload a video..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={isLoading}
        />
        <button type="submit" className="send-btn" disabled={isLoading || !input.trim()}>
          Send
        </button>
      </form>
    </div>
  )
}

export default App
