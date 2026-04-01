import React from 'react';
import { ShieldCheck, Server, Database, ThermometerSnowflake, GaugeCircle, HardDrive, Activity } from 'lucide-react';

const Sidebar = ({ activeModule }) => {

  const nodeStyle = (isActive) => `
    p-4 rounded-2xl border transition-all duration-300 flex items-center justify-between
    ${isActive 
      ? 'bg-blue-50 border-blue-300 shadow-[0_4px_20px_rgba(59,130,246,0.15)] ring-1 ring-blue-400 scale-[1.02]' 
      : 'bg-white border-slate-200 hover:border-blue-200 hover:bg-slate-50'
    }
  `;

  return (
    <div className="hidden md:flex flex-col w-80 bg-slate-50 border-r border-slate-200 p-6 relative z-10 shrink-0">
      
      {/* Brand Header */}
      <div className="flex items-center gap-4 mb-10 pb-6 border-b border-slate-200">
        <div className="p-2.5 bg-gradient-to-tr from-blue-600 to-indigo-500 rounded-xl shadow-md flex items-center justify-center">
          <ShieldCheck className="w-6 h-6 text-white" />
        </div>
        <div>
          <h2 className="text-xl font-bold text-slate-800 tracking-tight">The Foreman</h2>
          <p className="text-xs text-slate-500 font-medium flex items-center gap-1.5 mt-0.5">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            System Online
          </p>
        </div>
      </div>

      {/* Connection Status */}
      <div className="mb-10">
        <h3 className="text-xs uppercase text-slate-400 font-bold tracking-wider mb-4 px-1">Network Status</h3>
        <div className="space-y-3 px-1">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-1.5 bg-white border border-slate-200 rounded-md shadow-sm"><Server className="w-4 h-4 text-slate-500" /></div>
              <span className="text-sm font-medium text-slate-700">Gateway API</span>
            </div>
            <span className="text-[10px] text-emerald-700 font-bold bg-emerald-100 px-2 py-0.5 rounded-full border border-emerald-200">Connected</span>
          </div>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-1.5 bg-white border border-slate-200 rounded-md shadow-sm"><Database className="w-4 h-4 text-slate-500" /></div>
              <span className="text-sm font-medium text-slate-700">PostgreSQL</span>
            </div>
            <span className="text-[10px] text-emerald-700 font-bold bg-emerald-100 px-2 py-0.5 rounded-full border border-emerald-200">Connected</span>
          </div>
        </div>
      </div>

      {/* Active Models */}
      <div className="flex-1">
        <h3 className="text-xs uppercase text-slate-400 font-bold tracking-wider mb-4 px-1 flex items-center justify-between">
          <span>Monitored Nodes</span>
          {activeModule && <Activity className="w-4 h-4 text-blue-500 animate-pulse" />}
        </h3>
        <div className="space-y-4">
          
          {/* Node 1 */}
          <div className={nodeStyle(activeModule === 'coldroom')}>
            <div>
              <div className="flex items-center gap-2.5 mb-1.5">
                <ThermometerSnowflake className={`w-4 h-4 ${activeModule === 'coldroom' ? 'text-blue-600' : 'text-slate-400'}`} />
                <span className={`text-sm font-bold ${activeModule === 'coldroom' ? 'text-blue-900' : 'text-slate-700'}`}>Coldrooms</span>
              </div>
              <p className="text-xs text-slate-500">HF: /lstm_autoencoder</p>
            </div>
            <div className="flex flex-col items-end gap-1">
              <span className="text-[10px] font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">8 ACTIVE</span>
              {activeModule === 'coldroom' && <span className="text-[10px] text-blue-600 font-bold animate-pulse">Running...</span>}
            </div>
          </div>

          {/* Node 2 */}
          <div className={nodeStyle(activeModule === 'refinery_1_6')}>
            <div>
              <div className="flex items-center gap-2.5 mb-1.5">
                <GaugeCircle className={`w-4 h-4 ${activeModule === 'refinery_1_6' ? 'text-blue-600' : 'text-slate-400'}`} />
                <span className={`text-sm font-bold ${activeModule === 'refinery_1_6' ? 'text-blue-900' : 'text-slate-700'}`}>Refinery T1-T6</span>
              </div>
              <p className="text-xs text-slate-500">HF: /tank_lstm_update</p>
            </div>
            <div className="flex flex-col items-end gap-1">
              <span className="text-[10px] font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">6 ACTIVE</span>
              {activeModule === 'refinery_1_6' && <span className="text-[10px] text-blue-600 font-bold animate-pulse">Running...</span>}
            </div>
          </div>

          {/* Node 3 */}
          <div className={nodeStyle(activeModule === 'refinery_7_13')}>
             <div>
              <div className="flex items-center gap-2.5 mb-1.5">
                <HardDrive className={`w-4 h-4 ${activeModule === 'refinery_7_13' ? 'text-blue-600' : 'text-slate-400'}`} />
                <span className={`text-sm font-bold ${activeModule === 'refinery_7_13' ? 'text-blue-900' : 'text-slate-700'}`}>Refinery T7-T13</span>
              </div>
              <p className="text-xs text-slate-500">HF: /tank_lstm_7_13</p>
            </div>
            <div className="flex flex-col items-end gap-1">
              <span className="text-[10px] font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">7 ACTIVE</span>
              {activeModule === 'refinery_7_13' && <span className="text-[10px] text-blue-600 font-bold animate-pulse">Running...</span>}
            </div>
          </div>

        </div>
      </div>

    </div>
  );
};

export default Sidebar;
