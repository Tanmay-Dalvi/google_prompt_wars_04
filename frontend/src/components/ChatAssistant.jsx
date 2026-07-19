import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiSend } from 'react-icons/fi';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

const createMessageId = () => `${Date.now()}-${Math.random().toString(16).slice(2)}`;

export default function ChatAssistant() {
  const { language, userRole, selectedStadium, t } = useApp();
  const [messages, setMessages] = useState([{ id: createMessageId(), role: 'assistant', content: t('welcome') }]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [suggestions, setSuggestions] = useState([]);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  useEffect(() => {
    const defaultSugs = {
      fan: ["Where is my seat?", "What food is available?", "How do I reach the stadium?"],
      volunteer: ["What are my duties today?", "Where is the briefing room?", "Emergency procedures?"],
      staff: ["Current crowd levels?", "Any active incidents?", "Transport status update?"]
    };
    setSuggestions(defaultSugs[userRole] || []);
  }, [userRole]);

  useEffect(() => {
    setMessages([{ id: createMessageId(), role: 'assistant', content: t('welcome') }]);
  }, [language, userRole, t]);

  const sendMessage = async (text) => {
    if (!text.trim()) return;
    const newMsg = { id: createMessageId(), role: 'user', content: text };
    const newHistory = [...messages, newMsg].slice(-50);
    setMessages(newHistory);
    setInput('');
    setIsTyping(true);

    try {
      const res = await fetch(apiUrl('/chat/message'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: text,
          language,
          stadium_id: selectedStadium,
          user_role: userRole,
          conversation_history: messages.slice(-10)
        })
      });
      if (!res.ok) throw new Error('API Error');
      const data = await res.json();
      setMessages([...newHistory, { id: createMessageId(), role: 'assistant', content: data.reply }]);
      if (data.suggestions?.length) setSuggestions(data.suggestions);
    } catch (err) {
      console.error(err);
      setMessages([...newHistory, { id: createMessageId(), role: 'assistant', content: `Connection error. ${t('error_retry')}` }]);
    } finally {
      setIsTyping(false);
    }
  };

  return (
    <div className="flex flex-col h-[600px] max-h-[80vh] bg-navy-card rounded-xl border border-gray-800 overflow-hidden shadow-xl">
      <div className="bg-navy p-4 border-b border-gray-800 flex justify-between items-center">
        <h2 className="font-display font-bold text-lg text-gold flex items-center gap-2">
          <span>⚽</span> StadiumIQ Assistant
        </h2>
        <span className="text-xs bg-gray-800 px-2 py-1 rounded text-gray-300 capitalize">{userRole}</span>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4 space-y-4" aria-live="polite">
        <AnimatePresence initial={false}>
          {messages.map((msg) => (
            <motion.div 
              key={msg.id}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`max-w-[85%] rounded-2xl p-3 ${msg.role === 'user' ? 'bg-gold text-navy rounded-tr-sm' : 'bg-gray-800 text-white rounded-tl-sm'}`}>
                {msg.content}
              </div>
            </motion.div>
          ))}
          {isTyping && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex justify-start">
              <div className="bg-gray-800 rounded-2xl p-4 rounded-tl-sm flex gap-1 items-center h-10">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        <div ref={bottomRef} />
      </div>

      <div className="p-3 bg-navy border-t border-gray-800">
        <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-hide">
          {suggestions.map((sug, i) => (
            <button 
              key={i} 
              onClick={() => sendMessage(sug)}
              className="whitespace-nowrap text-xs bg-gray-800 hover:bg-gray-700 text-gray-300 px-3 py-1.5 rounded-full border border-gray-700 transition-colors"
            >
              {sug}
            </button>
          ))}
        </div>
        <form 
          onSubmit={(e) => { e.preventDefault(); sendMessage(input); }}
          className="flex gap-2"
        >
          <input 
            type="text" 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={t('chat_placeholder')}
            aria-label="Chat input"
            className="flex-1 bg-gray-900 border border-gray-700 rounded-lg px-4 py-2 focus:outline-none focus:border-gold focus:ring-1 focus:ring-gold text-white"
          />
          <button 
            type="submit" 
            disabled={!input.trim() || isTyping}
            aria-label={t('send')}
            className="bg-gold hover:bg-gold-light text-navy p-3 rounded-lg disabled:opacity-50 transition-colors flex items-center justify-center"
          >
            <FiSend />
          </button>
        </form>
      </div>
    </div>
  );
}
