import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import { Send, Bot, User, Loader2 } from 'lucide-react';

const API_URL = "http://localhost:8000/chat";

const ChatPanel = ({ setActiveModule }) => {
    const [messages, setMessages] = useState([
        { role: 'assistant', text: 'Hello! I am The Foreman. How can I assist you with the industrial monitoring systems today?' }
    ]);
    const [input, setInput] = useState("");
    const [isLoading, setIsLoading] = useState(false);
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleSend = async (e) => {
        e.preventDefault();
        if (!input.trim()) return;

        // Simple heuristic to highlight the sidebar module
        const lowerInput = input.toLowerCase();
        
        // Prioritize Tank/Refinery logic first because of broader multi-word matches
        if (lowerInput.includes('tank') || lowerInput.includes('refinery') || lowerInput.includes('refinary') || lowerInput.includes('physical') || lowerInput.includes('level')) {
            const match = lowerInput.match(/\d+/);
            if (match) {
                const num = parseInt(match[0]);
                if (num >= 7 && num <= 13) setActiveModule('refinery_7_13');
                else setActiveModule('refinery_1_6');
            } else {
                setActiveModule('refinery_1_6');
            }
        } else if (lowerInput.includes('cold') || lowerInput.includes('room') || lowerInput.includes('temp')) {
            setActiveModule('coldroom');
        } else {
            setActiveModule(null);
        }

        const userMsg = { role: 'user', text: input };
        setMessages(prev => [...prev, userMsg]);
        setInput("");
        setIsLoading(true);

        try {
            const response = await axios.post(API_URL, { message: input });
            const botMsg = { role: 'assistant', text: response.data.response };
            setMessages(prev => [...prev, botMsg]);
        } catch (error) {
            const errorMsg = { role: 'assistant', text: "Error: Could not reach the backend API Gateway. Ensure the server is running on port 8000." };
            setMessages(prev => [...prev, errorMsg]);
            console.error(error);
        } finally {
            setIsLoading(false);
            setActiveModule(null); // remove highlight when execution is done
        }
    };

    return (
        <div className="flex-1 flex flex-col relative bg-slate-50 border-x sm:border-x-0 border-slate-200">
            
            {/* Simple Clean Header */}
            <header className="flex items-center justify-between px-8 py-5 border-b border-slate-200 bg-white/80 backdrop-blur-md sticky top-0 z-20">
                <div className="flex items-center gap-4">
                    <div className="p-2.5 bg-slate-100 rounded-full text-blue-600">
                        <Bot className="w-6 h-6" />
                    </div>
                    <div>
                        <h1 className="text-lg font-bold text-slate-800 tracking-tight leading-none">
                            The Foreman
                        </h1>
                        <p className="text-xs text-slate-500 font-medium mt-1">Supervising Industrial Systems</p>
                    </div>
                </div>
            </header>

            {/* Chat Area */}
            <div className="flex-1 overflow-y-auto p-4 sm:p-8 scroll-smooth space-y-6 [&::-webkit-scrollbar]:w-2 [&::-webkit-scrollbar-thumb]:bg-slate-300 [&::-webkit-scrollbar-track]:bg-transparent">
                
                {/* System Guide Card */}
                <div className="bg-blue-50 border border-blue-100 rounded-2xl p-5 mb-8 shadow-sm">
                    <div className="flex items-start gap-4">
                        <div className="p-2 bg-blue-600 rounded-lg text-white">
                            <Bot className="w-5 h-5" />
                        </div>
                        <div>
                            <h3 className="text-sm font-bold text-blue-900 mb-1">Operational Guide</h3>
                            <div className="text-xs text-blue-700 leading-relaxed space-y-1">
                                <p>To analyze specific systems, please follow the naming conventions:</p>
                                <ul className="list-none space-y-0.5">
                                    <li>• <span className="font-bold">Coldrooms:</span> Use "coldroom 1" through "coldroom 9" (1-9 trained).</li>
                                    <li>• <span className="font-bold">Refinery:</span> Use the format "physical 01" to "physical 13".</li>
                                </ul>
                            </div>
                        </div>
                    </div>
                </div>

                {messages.map((msg, idx) => (
                    <div key={idx} className={`flex w-full ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                        <div className={`flex gap-3 max-w-[85%] sm:max-w-[70%] ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
                            
                            {/* Avatar */}
                            <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center mt-1 shadow-sm ${
                                msg.role === 'user' 
                                    ? 'bg-slate-200 text-slate-600' 
                                    : 'bg-gradient-to-tr from-blue-600 to-indigo-500 text-white'
                            }`}>
                                {msg.role === 'user' ? <User size={16} /> : <Bot size={16} />}
                            </div>

                            {/* Bubble */}
                            <div className={`px-5 py-4 rounded-3xl text-[14px] leading-relaxed shadow-sm ${
                                msg.role === 'user'
                                    ? 'bg-blue-600 text-white rounded-tr-sm border border-blue-700/50'
                                    : 'bg-white text-slate-700 border border-slate-200 rounded-tl-sm'
                                }`}>
                                <div className="whitespace-pre-wrap">
                                    {msg.text}
                                </div>
                            </div>

                        </div>
                    </div>
                ))}

                {isLoading && (
                    <div className="flex w-full justify-start">
                        <div className="flex gap-3 flex-row max-w-[85%]">
                            <div className="flex-shrink-0 w-8 h-8 mt-1 rounded-full flex items-center justify-center shadow-sm bg-gradient-to-tr from-blue-600 to-indigo-500 text-white">
                                <Bot size={16} />
                            </div>
                            <div className="px-5 py-3.5 rounded-3xl shadow-sm bg-white text-slate-700 border border-slate-200 rounded-tl-sm flex items-center gap-3">
                                <Loader2 className="w-4 h-4 animate-spin text-blue-500" />
                                <span className="text-sm font-medium text-slate-500">Executing diagnostic checks...</span>
                            </div>
                        </div>
                    </div>
                )}
                <div ref={messagesEndRef} className="h-1 pb-4" />
            </div>

            {/* Input Area */}
            <div className="p-4 sm:p-6 bg-white border-t border-slate-200 relative z-10 shadow-[0_-10px_40px_rgba(0,0,0,0.02)]">
                <form onSubmit={handleSend} className="relative flex items-center w-full mx-auto max-w-4xl">
                    <input
                        type="text"
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        placeholder="Type a message to The Foreman..."
                        className="w-full bg-slate-50 border border-slate-300 text-slate-800 placeholder-slate-400 rounded-full pl-6 pr-16 py-4 focus:outline-none focus:ring-2 focus:ring-blue-500/30 focus:border-blue-500 transition-all shadow-input"
                        disabled={isLoading}
                    />
                    <button
                        type="submit"
                        disabled={!input.trim() || isLoading}
                        className="absolute right-2 top-2 bottom-2 aspect-square flex items-center justify-center bg-blue-600 text-white rounded-full hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-white disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-md active:scale-95"
                    >
                        <Send size={18} className={`transition-transform duration-300 ${input.trim() ? "translate-x-0.5" : ""}`} />
                    </button>
                </form>
            </div>

        </div>
    );
};

export default ChatPanel;
