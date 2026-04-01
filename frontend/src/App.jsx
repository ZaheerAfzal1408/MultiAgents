import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import ChatPanel from './components/ChatPanel';

function App() {
  const [activeModule, setActiveModule] = useState(null);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800 flex font-sans transition-all duration-300 relative overflow-hidden selection:bg-blue-200 selection:text-blue-900">
      
      {/* Soft Background Layer */}
      <div className="absolute inset-0 z-0 bg-gradient-to-br from-white to-slate-100/50 pointer-events-none" />

      {/* Main Center Layout */}
      <div className="flex w-full h-[calc(100vh-2rem)] md:h-[calc(100vh-4rem)] md:max-w-7xl mx-auto md:my-8 z-20 bg-white shadow-[0_8px_30px_rgb(0,0,0,0.04)] sm:rounded-3xl border border-slate-200 overflow-hidden flex-col md:flex-row">
        <Sidebar activeModule={activeModule} />
        <ChatPanel setActiveModule={setActiveModule} />
      </div>

    </div>
  );
}

export default App;
