import { useState } from 'react'
import axios from 'axios'
import { motion, AnimatePresence } from 'framer-motion'
import {
  ShieldCheck,
  ShieldAlert,
  Newspaper,
  Search,
  ExternalLink,
  ChevronRight,
  TrendingUp,
  AlertTriangle,
  CheckCircle2,
  BrainCircuit
} from 'lucide-react'
import './App.css'

function App() {
  const [inputTitle, setInputTitle] = useState('')
  const [inputText, setInputText] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handlePredict = async () => {
    if (!inputTitle && !inputText) {
      setError('Please provide at least a title or content to analyze.')
      return
    }
    setError('')
    setLoading(true)
    setResult(null)

    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const response = await axios.post(`${apiUrl}/predict`, {
        title: inputTitle,
        text: inputText
      })

      // Simulate slight delay for dramatic effect if response is too fast
      if (response.data) {
        setTimeout(() => {
          setResult(response.data)
          setLoading(false)
        }, 800)
      }
    } catch (err) {
      console.error(err)
      setError('Connection failed. Please ensure the analysis engine is online.')
      setLoading(false)
    }
  }

  const isReal = result?.prediction === 'REAL'

  return (
    <div className="w-full min-h-screen text-slate-100 font-sans selection:bg-blue-500/30">
      {/* Navbar */}
      <nav className="w-full border-b border-slate-800 bg-slate-900/50 backdrop-blur-md fixed top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="p-2 bg-gradient-to-tr from-blue-600 to-indigo-600 rounded-lg">
              <ShieldCheck className="w-6 h-6 text-white" />
            </div>
            <span className="text-xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-blue-200 to-indigo-200">
              Veritas AI
            </span>
          </div>
          <div className="text-xs font-medium text-slate-500 px-3 py-1 rounded-full border border-slate-800 bg-slate-900">
            v2.1 Stable
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="pt-24 pb-20 px-6 max-w-7xl mx-auto grid lg:grid-cols-2 gap-12 items-start">

        {/* Left Column: Input */}
        <div className="space-y-8">
          <div>
            <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight text-white mb-4 leading-tight">
              Detect Misinformation <br />
              <span className="text-blue-500">In Real-Time</span>
            </h1>
            <p className="text-slate-400 text-lg max-w-lg">
              Advanced neural networks combined with live fact-checking to verify news credibility instantly.
            </p>
          </div>

          <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-1 shadow-2xl backdrop-blur-sm">
            <div className="bg-slate-900 rounded-xl p-6 space-y-6">
              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-300 flex items-center gap-2">
                  <Newspaper className="w-4 h-4 text-blue-500" />
                  Headline
                </label>
                <input
                  type="text"
                  value={inputTitle}
                  onChange={(e) => setInputTitle(e.target.value)}
                  placeholder="e.g., 'NASA discovers new planet...'"
                  className="w-full bg-slate-950/50 border border-slate-700/50 rounded-lg px-4 py-3 text-white placeholder:text-slate-600 focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition-all font-medium"
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-300 flex items-center gap-2">
                  <Search className="w-4 h-4 text-blue-500" />
                  Article Content
                </label>
                <textarea
                  value={inputText}
                  onChange={(e) => setInputText(e.target.value)}
                  placeholder="Paste the full article content here for deeper analysis..."
                  className="w-full h-40 bg-slate-950/50 border border-slate-700/50 rounded-lg px-4 py-3 text-white placeholder:text-slate-600 focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition-all resize-none"
                />
              </div>

              <AnimatePresence>
                {error && (
                  <motion.div
                    initial={{ opacity: 0, height: 0 }}
                    animate={{ opacity: 1, height: 'auto' }}
                    exit={{ opacity: 0, height: 0 }}
                    className="flex items-center gap-2 text-rose-400 text-sm bg-rose-950/30 p-3 rounded-lg border border-rose-900/50"
                  >
                    <AlertTriangle className="w-4 h-4" />
                    {error}
                  </motion.div>
                )}
              </AnimatePresence>

              <button
                onClick={handlePredict}
                disabled={loading}
                className="w-full group relative overflow-hidden bg-blue-600 hover:bg-blue-500 disabled:bg-slate-800 disabled:cursor-not-allowed text-white font-semibold py-4 rounded-xl transition-all duration-300 shadow-[0_0_20px_rgba(37,99,235,0.3)] hover:shadow-[0_0_30px_rgba(37,99,235,0.5)]"
              >
                <div className="flex items-center justify-center gap-2 z-10 relative">
                  {loading ? (
                    <>
                      <BrainCircuit className="w-5 h-5 animate-spin" />
                      <span>Processing Neural Stream...</span>
                    </>
                  ) : (
                    <>
                      <ShieldCheck className="w-5 h-5" />
                      <span>Analyze Credibility</span>
                    </>
                  )}
                </div>
              </button>
            </div>
          </div>

          <div className="flex gap-6 text-sm text-slate-500">
            <div className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-500" />
              <span>99.5% ML Accuracy</span>
            </div>
            <div className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-500" />
              <span>Live Web Verification</span>
            </div>
            <div className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-500" />
              <span>Context Aware</span>
            </div>
          </div>
        </div>

        {/* Right Column: Results */}
        <div className="lg:sticky lg:top-24">
          <AnimatePresence mode="wait">
            {!result && !loading && (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="h-full flex flex-col items-center justify-center text-center p-12 border-2 border-dashed border-slate-800 rounded-3xl text-slate-600"
              >
                <BrainCircuit className="w-16 h-16 mb-4 opacity-50" />
                <h3 className="text-xl font-medium text-slate-500">Ready to Analyze</h3>
                <p className="text-sm mt-2 max-w-xs">Enter a headline or article content to begin the multi-layer verification process.</p>
              </motion.div>
            )}

            {result && (
              <motion.div
                key="result"
                initial={{ opacity: 0, scale: 0.95, y: 20 }}
                animate={{ opacity: 1, scale: 1, y: 0 }}
                transition={{ duration: 0.4, type: "spring" }}
                className="space-y-6"
              >
                {/* Result Card */}
                <div className={`relative overflow-hidden rounded-3xl p-8 border ${isReal ? 'bg-emerald-950/10 border-emerald-500/30' : 'bg-rose-950/10 border-rose-500/30'}`}>
                  {/* Background Glow */}
                  <div className={`absolute top-0 right-0 w-64 h-64 rounded-full blur-[100px] opacity-20 transform translate-x-1/2 -translate-y-1/2 ${isReal ? 'bg-emerald-500' : 'bg-rose-500'}`} />

                  <div className="relative z-10">
                    <div className="flex items-start justify-between mb-8">
                      <div>
                        <p className="text-sm font-medium text-slate-400 uppercase tracking-wider mb-1">Authenticity Rating</p>
                        <h2 className={`text-4xl font-bold flex items-center gap-3 ${isReal ? 'text-emerald-400' : 'text-rose-400'}`}>
                          {isReal ? 'Likely Real' : 'Likely Fake'}
                          {isReal ? <ShieldCheck className="w-8 h-8" /> : <ShieldAlert className="w-8 h-8" />}
                        </h2>
                      </div>
                      <div className="text-right">
                        <p className="text-sm font-medium text-slate-400 uppercase tracking-wider mb-1">Confidence</p>
                        <div className={`text-2xl font-mono font-bold ${isReal ? 'text-emerald-400' : 'text-rose-400'}`}>
                          {result.confidence}%
                        </div>
                      </div>
                    </div>

                    {/* Meter Bar */}
                    <div className="w-full bg-slate-900/50 rounded-full h-4 mb-2 overflow-hidden border border-slate-800">
                      <motion.div
                        initial={{ width: 0 }}
                        animate={{ width: `${result.confidence}%` }}
                        transition={{ duration: 1, delay: 0.2 }}
                        className={`h-full rounded-full ${isReal ? 'bg-gradient-to-r from-emerald-600 to-teal-400' : 'bg-gradient-to-r from-rose-600 to-orange-400'}`}
                      />
                    </div>
                    <p className="text-sm text-slate-400 mt-4 leading-relaxed">
                      {result.message}
                    </p>
                  </div>
                </div>

                {/* Verified Sources Card */}
                {result.verified_sources && result.verified_sources.length > 0 ? (
                  <motion.div
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 0.3 }}
                    className="bg-slate-900/50 border border-slate-800 rounded-2xl p-6"
                  >
                    <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
                      <Search className="w-5 h-5 text-blue-500" />
                      Fact-Check Sources
                    </h3>
                    <div className="space-y-3">
                      {result.verified_sources.map((source, idx) => (
                        <a
                          key={idx}
                          href={source.link}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="block group bg-slate-950/50 border border-slate-800 rounded-lg p-4 hover:border-blue-500/50 hover:bg-slate-900 transition-all"
                        >
                          <div className="flex items-start justify-between">
                            <div>
                              <div className="text-xs font-bold text-blue-400 mb-1 uppercase tracking-wide">
                                {source.source}
                              </div>
                              <div className="text-sm text-slate-200 group-hover:text-blue-200 transition-colors line-clamp-1">
                                {source.title}
                              </div>
                            </div>
                            <ExternalLink className="w-4 h-4 text-slate-600 group-hover:text-blue-400 transition-colors" />
                          </div>
                        </a>
                      ))}
                    </div>
                  </motion.div>
                ) : (
                  <motion.div
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    transition={{ delay: 0.3 }}
                    className="flex flex-col items-center justify-center p-8 bg-slate-900/30 border border-slate-800/50 rounded-2xl text-slate-500 text-sm italic"
                  >
                    <span>No direct matches found in trusted live sources.</span>
                    <span className="text-xs text-slate-600 mt-1">This does not automatically mean it's fake, just unverified.</span>
                  </motion.div>
                )}
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </main>
    </div>
  )
}

export default App
