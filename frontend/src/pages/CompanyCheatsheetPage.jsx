import React, { useState, useEffect, useMemo } from 'react';
import {
  Building2,
  Sparkles,
  Search,
  CheckCircle2,
  HelpCircle,
  Code2,
  Layers,
  Award,
  ArrowRight,
  Flame,
  Volume2,
  VolumeX,
  Mic,
  MicOff,
  Copy,
  Check,
  Download,
  Printer,
  ChevronDown,
  ChevronUp,
  RefreshCw,
  Eye,
  EyeOff,
  BookOpen,
  Briefcase,
  Zap,
  Clock,
  AlertTriangle,
  Lightbulb,
  ExternalLink,
  PlusCircle,
  X
} from 'lucide-react';
import { CURATED_COMPANY_CHEATSHEETS, DEFAULT_COMPANIES_LIST } from '../data/companyCheatsheetsData';
import { getCompanyCheatsheet, generateCustomCheatsheet, getCheatsheetsList } from '../services/api';
import { speakText, stopSpeaking, isSpeechRecognitionSupported, createSpeechRecognizer } from '../services/speech';

export default function CompanyCheatsheetPage({
  initialCompany = 'TCS',
  candidateProfile = null,
  rawResumeText = '',
  onStartCompanyInterview,
  onBackToLanding,
  groqConnected = false,
  onOpenApiKeyModal
}) {
  const [selectedCompanyKey, setSelectedCompanyKey] = useState(initialCompany);
  const [cheatsheetData, setCheatsheetData] = useState(() => {
    return CURATED_COMPANY_CHEATSHEETS[initialCompany] || CURATED_COMPANY_CHEATSHEETS['TCS'];
  });
  const [loading, setLoading] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [activeTab, setActiveTab] = useState('questions'); // 'rounds' | 'questions' | 'behavioral' | 'cheatcodes' | 'code'
  const [questionCategoryFilter, setQuestionCategoryFilter] = useState('All');
  
  // Interactive features
  const [revealedAnswers, setRevealedAnswers] = useState({});
  const [speakingQuestionId, setSpeakingQuestionId] = useState(null);
  const [copiedCodeId, setCopiedCodeId] = useState(null);
  const [selfTestMode, setSelfTestMode] = useState(false); // hides all model answers until clicked
  
  // Quick voice answer practice inside cheatsheet
  const [activeRecordingId, setActiveRecordingId] = useState(null);
  const [recordedAnswers, setRecordedAnswers] = useState({});
  const [recognizerRef, setRecognizerRef] = useState(null);

  // AI Custom Generator Modal
  const [isGeneratorOpen, setIsGeneratorOpen] = useState(false);
  const [customCompanyName, setCustomCompanyName] = useState('');
  const [customRole, setCustomRole] = useState('Software Engineer');
  const [useResumeSkills, setUseResumeSkills] = useState(Boolean(candidateProfile));
  const [isGenerating, setIsGenerating] = useState(false);
  const [generationError, setGenerationError] = useState('');

  // Available companies list
  const [companiesList, setCompaniesList] = useState(DEFAULT_COMPANIES_LIST);

  // Sync when initialCompany prop changes
  useEffect(() => {
    if (initialCompany && CURATED_COMPANY_CHEATSHEETS[initialCompany]) {
      setSelectedCompanyKey(initialCompany);
      setCheatsheetData(CURATED_COMPANY_CHEATSHEETS[initialCompany]);
    }
  }, [initialCompany]);

  // Handle company switch
  const handleSelectCompany = async (companyKey) => {
    stopSpeaking();
    setSpeakingQuestionId(null);
    setSelectedCompanyKey(companyKey);
    setSearchQuery('');
    setQuestionCategoryFilter('All');

    // If pre-baked locally, display instantly
    if (CURATED_COMPANY_CHEATSHEETS[companyKey]) {
      setCheatsheetData(CURATED_COMPANY_CHEATSHEETS[companyKey]);
    } else {
      // Fetch from backend
      setLoading(true);
      try {
        const res = await getCompanyCheatsheet(companyKey);
        if (res?.success && res.cheatsheet) {
          setCheatsheetData(res.cheatsheet);
        }
      } catch (e) {
        console.error('Failed to load company cheatsheet:', e);
      } finally {
        setLoading(false);
      }
    }
  };

  // Toggle reveal for a single question
  const toggleRevealAnswer = (id) => {
    setRevealedAnswers(prev => ({
      ...prev,
      [id]: !prev[id]
    }));
  };

  // Text-to-Speech audio reader
  const handleToggleSpeak = (id, text) => {
    if (speakingQuestionId === id) {
      stopSpeaking();
      setSpeakingQuestionId(null);
      return;
    }
    stopSpeaking();
    setSpeakingQuestionId(id);
    speakText(
      text,
      () => setSpeakingQuestionId(id),
      () => setSpeakingQuestionId(null),
      () => setSpeakingQuestionId(null)
    );
  };

  // Stop audio on unmount
  useEffect(() => {
    return () => {
      stopSpeaking();
      if (recognizerRef) {
        try { recognizerRef.stop(); } catch (e) {}
      }
    };
  }, [recognizerRef]);

  // Voice recording practice
  const handleToggleVoicePractice = (questionId) => {
    if (!isSpeechRecognitionSupported()) {
      alert('Speech recognition is not supported in this browser. Please use Google Chrome, Edge, or Safari.');
      return;
    }

    if (activeRecordingId === questionId) {
      // Stop recording
      if (recognizerRef) {
        try { recognizerRef.stop(); } catch (e) {}
      }
      setActiveRecordingId(null);
      return;
    }

    // Stop existing
    if (recognizerRef) {
      try { recognizerRef.stop(); } catch (e) {}
    }

    let finalTranscript = recordedAnswers[questionId] || '';

    const rec = createSpeechRecognizer({
      onStart: () => {
        setActiveRecordingId(questionId);
      },
      onResult: (transcript, isFinal) => {
        if (isFinal) {
          finalTranscript = finalTranscript ? `${finalTranscript} ${transcript}` : transcript;
          setRecordedAnswers(prev => ({ ...prev, [questionId]: finalTranscript }));
        }
      },
      onError: (err) => {
        console.warn('Speech error:', err);
        setActiveRecordingId(null);
      },
      onEnd: () => {
        setActiveRecordingId(null);
      }
    });

    if (rec) {
      setRecognizerRef(rec);
      try {
        rec.start();
      } catch (e) {
        console.warn('Could not start recognition:', e);
      }
    }
  };

  // Copy code snippet
  const handleCopyCode = (id, code) => {
    navigator.clipboard.writeText(code);
    setCopiedCodeId(id);
    setTimeout(() => setCopiedCodeId(null), 2000);
  };

  // Export Cheatsheet as Markdown file
  const handleExportMarkdown = () => {
    const sheet = cheatsheetData;
    let md = `# ${sheet.fullName || sheet.company} — Placement & Interview Cheatsheet\n`;
    md += `> ${sheet.tagline || ''}\n\n`;
    md += `## Overview\n${sheet.overview || ''}\n\n`;

    if (sheet.hiringTracks?.length) {
      md += `## Hiring Tracks & CTC Packages\n`;
      sheet.hiringTracks.forEach(t => {
        md += `- **${t.name}** (${t.package}): ${t.focus}\n`;
      });
      md += `\n`;
    }

    if (sheet.selectionRounds?.length) {
      md += `## Selection Rounds & Blueprint\n`;
      sheet.selectionRounds.forEach(r => {
        md += `### ${r.round}: ${r.title} (${r.duration})\n`;
        md += `- **Format**: ${r.format}\n`;
        md += `- **Key Topics**: ${(r.topics || []).join(', ')}\n`;
        md += `- **Insider Tip**: ${r.cutoffTip}\n\n`;
      });
    }

    if (sheet.frequentQuestions?.length) {
      md += `## High-Frequency Technical Interview Questions\n\n`;
      sheet.frequentQuestions.forEach((q, idx) => {
        md += `### Q${idx + 1}: ${q.question}\n`;
        md += `*Category: ${q.category} | ${q.frequency}*\n\n`;
        md += `**Model Answer:**\n${q.modelAnswer}\n\n`;
        if (q.keyBulletPoints?.length) {
          md += `**Key Bullet Points:**\n`;
          q.keyBulletPoints.forEach(bp => md += `- ${bp}\n`);
          md += `\n`;
        }
        if (q.commonPitfalls?.length) {
          md += `**Pitfalls to Avoid:** ${q.commonPitfalls.join('; ')}\n\n`;
        }
      });
    }

    if (sheet.cheatCodesAndLastMinute?.length) {
      md += `## 60-Minute Last Minute Cheat Codes\n`;
      sheet.cheatCodesAndLastMinute.forEach(code => {
        md += `- ${code}\n`;
      });
      md += `\n`;
    }

    const blob = new Blob([md], { type: 'text/markdown;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `${sheet.company.toLowerCase()}-prepwise-cheatsheet.md`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Generate Custom Cheatsheet with AI
  const handleGenerateCustom = async (e) => {
    e.preventDefault();
    if (!customCompanyName.trim()) return;

    if (!groqConnected) {
      if (onOpenApiKeyModal) onOpenApiKeyModal();
      return;
    }

    setIsGenerating(true);
    setGenerationError('');

    try {
      const skills = (useResumeSkills && candidateProfile?.skills) ? candidateProfile.skills : [];
      const resumeContext = (useResumeSkills && rawResumeText) ? rawResumeText.slice(0, 800) : '';

      const res = await generateCustomCheatsheet({
        company_name: customCompanyName.trim(),
        role: customRole.trim() || 'Software Engineer',
        candidate_skills: skills,
        resume_summary: resumeContext
      });

      if (res?.success && res.cheatsheet) {
        const newSheet = res.cheatsheet;
        const newKey = newSheet.company;
        
        // Add to companies list if not present
        if (!companiesList.some(c => c.company.toLowerCase() === newKey.toLowerCase())) {
          setCompaniesList(prev => [
            {
              company: newSheet.company,
              fullName: newSheet.fullName || newSheet.company,
              tagline: newSheet.tagline || 'AI Generated Custom Placement Track',
              badge: `${newSheet.company} Track`,
              brandColor: newSheet.brandColor || '#8b5cf6',
              accentGradient: newSheet.accentGradient || 'from-purple-600 via-indigo-600 to-slate-900',
              tracksCount: newSheet.hiringTracks?.length || 1,
              roundsCount: newSheet.selectionRounds?.length || 3,
              frequentQuestionsCount: newSheet.frequentQuestions?.length || 3,
              topTracks: (newSheet.hiringTracks || []).map(t => t.name)
            },
            ...prev
          ]);
        }

        setSelectedCompanyKey(newKey);
        setCheatsheetData(newSheet);
        setIsGeneratorOpen(false);
        setCustomCompanyName('');
      } else {
        setGenerationError('Could not generate cheatsheet. Please verify your Groq API key.');
      }
    } catch (err) {
      console.error('Custom cheatsheet error:', err);
      setGenerationError(err?.response?.data?.detail || err.message || 'Generation failed.');
    } finally {
      setIsGenerating(false);
    }
  };

  // Filtered technical questions based on category and search
  const filteredQuestions = useMemo(() => {
    if (!cheatsheetData?.frequentQuestions) return [];
    let list = cheatsheetData.frequentQuestions;

    if (questionCategoryFilter !== 'All') {
      list = list.filter(q => q.category.toLowerCase().includes(questionCategoryFilter.toLowerCase()));
    }

    if (searchQuery.trim()) {
      const qLower = searchQuery.toLowerCase();
      list = list.filter(q => 
        q.question.toLowerCase().includes(qLower) ||
        q.category.toLowerCase().includes(qLower) ||
        q.modelAnswer.toLowerCase().includes(qLower) ||
        (q.keyBulletPoints || []).some(bp => bp.toLowerCase().includes(qLower))
      );
    }

    return list;
  }, [cheatsheetData, questionCategoryFilter, searchQuery]);

  // Categories present in this company's questions
  const availableCategories = useMemo(() => {
    const set = new Set(['All']);
    (cheatsheetData?.frequentQuestions || []).forEach(q => {
      if (q.category) set.add(q.category);
    });
    return Array.from(set);
  }, [cheatsheetData]);

  // Highlight resume matches if candidate profile is present
  const matchingSkills = useMemo(() => {
    if (!candidateProfile?.skills || !cheatsheetData) return [];
    const resumeSkills = candidateProfile.skills.map(s => s.toLowerCase());
    const matched = [];
    (cheatsheetData.coreTopicsChecklist || []).forEach(cat => {
      (cat.items || []).forEach(item => {
        const itemLower = item.toLowerCase();
        resumeSkills.forEach(rs => {
          if (itemLower.includes(rs) && !matched.includes(rs)) {
            matched.push(rs);
          }
        });
      });
    });
    return matched;
  }, [candidateProfile, cheatsheetData]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-fadeIn">
      
      {/* Top Breadcrumb & Actions Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 pb-4 border-b border-slate-800">
        <div>
          <div className="flex items-center space-x-2">
            <button 
              onClick={onBackToLanding}
              className="text-xs font-semibold text-slate-400 hover:text-white transition-colors flex items-center space-x-1"
            >
              <span>Home</span>
            </button>
            <span className="text-slate-600 text-xs">/</span>
            <span className="text-xs font-semibold text-brand-300 flex items-center space-x-1">
              <BookOpen className="w-3.5 h-3.5 mr-1" />
              Company Cheatsheet Module
            </span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white mt-1 font-['Outfit'] tracking-tight flex items-center space-x-2">
            <span>Company Placement Cheatsheets</span>
            <span className="text-xs uppercase px-2 py-0.5 rounded-full bg-brand-500/20 text-brand-300 border border-brand-500/30 font-bold">
              Pro Intel
            </span>
          </h1>
          <p className="text-xs sm:text-sm text-slate-400 mt-0.5">
            Round blueprints, high-frequency technical questions, STAR model answers, and last-minute cheat codes.
          </p>
        </div>

        {/* Global Action Buttons */}
        <div className="flex flex-wrap items-center gap-2.5">
          <button
            onClick={() => setIsGeneratorOpen(true)}
            className="flex items-center space-x-1.5 px-3.5 py-2 rounded-xl text-xs font-bold bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white shadow-lg shadow-brand-500/20 hover:scale-105 transition-all"
            title="Generate a custom cheatsheet for any company or specific role using Groq LLM"
          >
            <Sparkles className="w-3.5 h-3.5 text-brand-200" />
            <span>Generate with AI</span>
          </button>

          <button
            onClick={handleExportMarkdown}
            className="flex items-center space-x-1.5 px-3 py-2 rounded-xl text-xs font-semibold bg-slate-900 border border-slate-800 hover:border-slate-700 text-slate-300 hover:text-white transition-all shadow-sm"
            title="Download Cheatsheet as Markdown file"
          >
            <Download className="w-3.5 h-3.5 text-slate-400" />
            <span className="hidden sm:inline">Export</span>
          </button>

          <button
            onClick={() => window.print()}
            className="flex items-center space-x-1.5 px-3 py-2 rounded-xl text-xs font-semibold bg-slate-900 border border-slate-800 hover:border-slate-700 text-slate-300 hover:text-white transition-all shadow-sm"
            title="Print or Save as PDF"
          >
            <Printer className="w-3.5 h-3.5 text-slate-400" />
            <span className="hidden sm:inline">Print</span>
          </button>
        </div>
      </div>

      {/* Company Selector Ribbon */}
      <div className="space-y-2">
        <div className="flex items-center justify-between">
          <label className="text-xs font-bold uppercase tracking-wider text-slate-400 flex items-center space-x-1.5">
            <Building2 className="w-3.5 h-3.5 text-brand-400" />
            <span>Select Company Track</span>
          </label>
          <span className="text-[11px] text-slate-400">
            Click any company to inspect its verified hiring blueprint
          </span>
        </div>

        <div className="flex items-center space-x-2 overflow-x-auto pb-2 scrollbar-thin">
          {companiesList.map((comp) => {
            const isSelected = selectedCompanyKey.toLowerCase() === comp.company.toLowerCase();
            return (
              <button
                key={comp.company}
                onClick={() => handleSelectCompany(comp.company)}
                className={`flex-shrink-0 flex items-center space-x-2.5 px-4 py-2.5 rounded-2xl border transition-all text-xs font-bold ${
                  isSelected
                    ? 'bg-gradient-to-r from-brand-600/30 to-indigo-600/30 border-brand-500 text-white shadow-lg shadow-brand-500/20 scale-[1.02]'
                    : 'bg-slate-900/80 border-slate-800 text-slate-400 hover:text-slate-200 hover:border-slate-700 hover:bg-slate-850'
                }`}
              >
                <div 
                  className="w-3 h-3 rounded-full flex-shrink-0 shadow-sm"
                  style={{ backgroundColor: comp.brandColor || '#8b5cf6' }}
                />
                <span className="text-sm font-semibold">{comp.company}</span>
                {isSelected && (
                  <span className="w-1.5 h-1.5 rounded-full bg-brand-400 animate-pulse" />
                )}
              </button>
            );
          })}

          <button
            onClick={() => setIsGeneratorOpen(true)}
            className="flex-shrink-0 flex items-center space-x-1.5 px-3.5 py-2.5 rounded-2xl border border-dashed border-brand-500/50 bg-brand-500/10 hover:bg-brand-500/20 text-brand-300 text-xs font-bold transition-all"
          >
            <PlusCircle className="w-3.5 h-3.5 text-brand-400" />
            <span>+ Add Company</span>
          </button>
        </div>
      </div>

      {/* Main Company Hero Card */}
      {cheatsheetData && (
        <div className="relative rounded-3xl glass-panel-glow p-6 sm:p-8 border border-slate-800 shadow-2xl overflow-hidden">
          
          {/* Background Glow */}
          <div 
            className="absolute top-0 right-0 w-96 h-96 rounded-full opacity-10 filter blur-3xl pointer-events-none"
            style={{ backgroundColor: cheatsheetData.brandColor || '#8b5cf6' }}
          />

          <div className="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
            
            <div className="space-y-3 max-w-3xl">
              <div className="flex flex-wrap items-center gap-2">
                <span className="px-3 py-1 rounded-full text-xs font-bold bg-brand-500/20 text-brand-300 border border-brand-500/30 flex items-center space-x-1.5">
                  <Award className="w-3.5 h-3.5 text-brand-400" />
                  <span>{cheatsheetData.badge || `${cheatsheetData.company} Placement Track`}</span>
                </span>

                <span className="px-3 py-1 rounded-full text-xs font-semibold bg-slate-800/80 text-slate-300 border border-slate-700">
                  {cheatsheetData.selectionRounds?.length || 3} Selection Rounds
                </span>

                <span className="px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/15 text-emerald-300 border border-emerald-500/30 flex items-center space-x-1">
                  <Flame className="w-3.5 h-3.5 text-emerald-400" />
                  <span>{cheatsheetData.frequentQuestions?.length || 5} High-Yield Questions</span>
                </span>
              </div>

              <div>
                <h2 className="text-3xl sm:text-4xl font-extrabold text-white font-['Outfit'] tracking-tight">
                  {cheatsheetData.fullName || cheatsheetData.company}
                </h2>
                <p className="text-sm sm:text-base font-medium text-brand-300/90 mt-1">
                  {cheatsheetData.tagline}
                </p>
              </div>

              <p className="text-xs sm:text-sm text-slate-300 leading-relaxed font-normal">
                {cheatsheetData.overview}
              </p>

              {/* Package CTC Badges */}
              {cheatsheetData.hiringTracks && cheatsheetData.hiringTracks.length > 0 && (
                <div className="pt-2 flex flex-wrap items-center gap-2">
                  <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 mr-1">
                    Hiring Packages:
                  </span>
                  {cheatsheetData.hiringTracks.map((track, i) => (
                    <div 
                      key={i} 
                      className="px-2.5 py-1 rounded-xl bg-slate-900/90 border border-slate-800 text-xs flex items-center space-x-2"
                      title={track.focus}
                    >
                      <span className="font-bold text-slate-200">{track.name}</span>
                      <span className="text-brand-400 font-mono font-semibold">{track.package}</span>
                    </div>
                  ))}
                </div>
              )}

              {/* Resume Match Badge if available */}
              {matchingSkills.length > 0 && (
                <div className="pt-1 flex items-center space-x-2 text-xs text-emerald-400 bg-emerald-500/10 px-3 py-1.5 rounded-xl border border-emerald-500/20 max-w-fit">
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 flex-shrink-0" />
                  <span>
                    Your uploaded resume matches <strong>{matchingSkills.length} key competencies</strong> tested by {cheatsheetData.company}: {matchingSkills.slice(0, 4).join(', ')}
                  </span>
                </div>
              )}
            </div>

            {/* Launch Mock Interview CTA Box */}
            <div className="flex flex-col sm:flex-row lg:flex-col items-stretch gap-3 flex-shrink-0 lg:w-72">
              <button
                onClick={() => {
                  if (onStartCompanyInterview) {
                    onStartCompanyInterview(cheatsheetData.company);
                  }
                }}
                className="w-full px-5 py-3.5 rounded-2xl bg-gradient-to-r from-brand-600 via-indigo-600 to-purple-600 hover:from-brand-500 hover:to-purple-500 text-white font-bold text-sm shadow-xl shadow-brand-500/25 hover:scale-[1.02] transition-all flex items-center justify-center space-x-2.5 group"
              >
                <Mic className="w-4 h-4 text-brand-200 group-hover:scale-110 transition-transform" />
                <span>Simulate {cheatsheetData.company} Interview</span>
                <ArrowRight className="w-4 h-4 text-brand-200 group-hover:translate-x-1 transition-transform" />
              </button>

              <button
                onClick={() => setSelfTestMode(!selfTestMode)}
                className={`w-full px-4 py-2.5 rounded-2xl border text-xs font-semibold flex items-center justify-center space-x-2 transition-all ${
                  selfTestMode
                    ? 'bg-brand-500/20 border-brand-500/50 text-brand-200'
                    : 'bg-slate-900 border-slate-800 text-slate-300 hover:text-white hover:border-slate-700'
                }`}
                title="Hide model answers so you can test your knowledge first"
              >
                {selfTestMode ? <EyeOff className="w-3.5 h-3.5 text-brand-400" /> : <Eye className="w-3.5 h-3.5 text-slate-400" />}
                <span>{selfTestMode ? 'Self-Test Mode Active (Answers Hidden)' : 'Turn On Self-Test Mode'}</span>
              </button>
            </div>

          </div>
        </div>
      )}

      {/* Module Navigation Tabs */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-2">
        <div className="flex items-center space-x-1 sm:space-x-2 overflow-x-auto scrollbar-none">
          {[
            { id: 'questions', label: 'Technical Questions', icon: HelpCircle, count: cheatsheetData?.frequentQuestions?.length },
            { id: 'rounds', label: 'Round Blueprint', icon: Layers, count: cheatsheetData?.selectionRounds?.length },
            { id: 'behavioral', label: 'HR & STAR Drills', icon: Award, count: cheatsheetData?.behavioralAndHR?.length },
            { id: 'cheatcodes', label: '60-Min Revision', icon: Zap, count: cheatsheetData?.cheatCodesAndLastMinute?.length },
            { id: 'code', label: 'Code & SQL Snippets', icon: Code2, count: cheatsheetData?.codingSnippets?.length }
          ].map((tab) => {
            const Icon = tab.icon;
            const isActive = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center space-x-2 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold transition-all ${
                  isActive
                    ? 'bg-brand-600 text-white shadow-md shadow-brand-500/20'
                    : 'text-slate-400 hover:text-white hover:bg-slate-900/80'
                }`}
              >
                <Icon className="w-4 h-4" />
                <span>{tab.label}</span>
                {tab.count !== undefined && (
                  <span className={`text-[10px] px-1.5 py-0.2 rounded-full font-bold ${
                    isActive ? 'bg-white/20 text-white' : 'bg-slate-800 text-slate-400'
                  }`}>
                    {tab.count}
                  </span>
                )}
              </button>
            );
          })}
        </div>

        {/* Search Bar */}
        {activeTab === 'questions' && (
          <div className="relative w-full sm:w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-3.5 h-3.5 text-slate-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search questions or keywords..."
              className="w-full pl-9 pr-3 py-1.5 rounded-xl bg-slate-900 border border-slate-800 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-brand-500"
            />
            {searchQuery && (
              <button 
                onClick={() => setSearchQuery('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-500 hover:text-white"
              >
                <X className="w-3 h-3" />
              </button>
            )}
          </div>
        )}
      </div>

      {/* TAB 1: TECHNICAL FREQUENT QUESTIONS */}
      {activeTab === 'questions' && (
        <div className="space-y-6">
          
          {/* Category Filter Pills */}
          <div className="flex flex-wrap items-center gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 mr-1">
              Filter Category:
            </span>
            {availableCategories.map(cat => (
              <button
                key={cat}
                onClick={() => setQuestionCategoryFilter(cat)}
                className={`px-3 py-1 rounded-xl text-xs font-semibold transition-all ${
                  questionCategoryFilter === cat
                    ? 'bg-brand-500/20 border border-brand-500/40 text-brand-300'
                    : 'bg-slate-900 border border-slate-800 text-slate-400 hover:text-slate-200'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          {/* Questions List */}
          {filteredQuestions.length === 0 ? (
            <div className="p-12 text-center rounded-2xl glass-card border border-slate-800">
              <Search className="w-8 h-8 text-slate-600 mx-auto mb-3" />
              <p className="text-sm font-semibold text-slate-300">No questions matched your search criteria.</p>
              <button
                onClick={() => { setSearchQuery(''); setQuestionCategoryFilter('All'); }}
                className="mt-3 text-xs text-brand-400 hover:underline font-bold"
              >
                Clear all filters
              </button>
            </div>
          ) : (
            <div className="space-y-4">
              {filteredQuestions.map((q, idx) => {
                const isRevealed = selfTestMode ? Boolean(revealedAnswers[q.id]) : true;
                const isSpeaking = speakingQuestionId === q.id;
                const isRecording = activeRecordingId === q.id;
                const recordedText = recordedAnswers[q.id] || '';

                return (
                  <div
                    key={q.id || idx}
                    className="rounded-2xl glass-card border border-slate-800/90 p-5 sm:p-6 space-y-4 hover:border-slate-700/80 transition-all shadow-md"
                  >
                    {/* Question Header */}
                    <div className="flex flex-col sm:flex-row sm:items-start justify-between gap-3">
                      <div className="space-y-1.5 flex-1">
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="text-xs font-mono font-bold text-brand-400">
                            Q{idx + 1}
                          </span>
                          <span className="px-2.5 py-0.5 rounded-md text-[10px] font-bold bg-indigo-500/15 text-indigo-300 border border-indigo-500/30">
                            {q.category}
                          </span>
                          <span className="px-2.5 py-0.5 rounded-md text-[10px] font-bold bg-amber-500/15 text-amber-300 border border-amber-500/30">
                            {q.frequency}
                          </span>
                          <span className={`px-2 py-0.5 rounded-md text-[10px] font-semibold ${
                            q.difficulty === 'Hard' ? 'bg-rose-500/15 text-rose-300 border border-rose-500/30' :
                            q.difficulty === 'Medium' ? 'bg-amber-500/15 text-amber-300 border border-amber-500/30' :
                            'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                          }`}>
                            {q.difficulty}
                          </span>
                        </div>

                        <h3 className="text-base sm:text-lg font-bold text-white font-['Outfit'] leading-snug">
                          {q.question}
                        </h3>
                      </div>

                      {/* Action Controls for this question */}
                      <div className="flex items-center space-x-2 flex-shrink-0">
                        {/* Audio Speak Question */}
                        <button
                          onClick={() => handleToggleSpeak(q.id, q.question)}
                          className={`p-2 rounded-xl text-xs font-semibold border transition-all ${
                            isSpeaking
                              ? 'bg-brand-500 text-white border-brand-400 animate-pulse'
                              : 'bg-slate-900 border-slate-800 text-slate-400 hover:text-white hover:border-slate-700'
                          }`}
                          title={isSpeaking ? 'Stop Audio' : 'Listen to interviewer ask this question'}
                        >
                          {isSpeaking ? <VolumeX className="w-4 h-4" /> : <Volume2 className="w-4 h-4" />}
                        </button>

                        {/* Micro Voice Recorder for Spoken Practice */}
                        <button
                          onClick={() => handleToggleVoicePractice(q.id)}
                          className={`p-2 rounded-xl text-xs font-semibold border transition-all ${
                            isRecording
                              ? 'bg-rose-600 text-white border-rose-500 animate-pulse'
                              : 'bg-slate-900 border-slate-800 text-slate-400 hover:text-white hover:border-slate-700'
                          }`}
                          title={isRecording ? 'Stop Recording' : 'Practice speaking your answer'}
                        >
                          {isRecording ? <MicOff className="w-4 h-4" /> : <Mic className="w-4 h-4" />}
                        </button>

                        {/* Toggle Reveal Answer (especially in self-test mode) */}
                        {selfTestMode && (
                          <button
                            onClick={() => toggleRevealAnswer(q.id)}
                            className="px-3 py-1.5 rounded-xl bg-slate-900 border border-slate-800 text-xs font-bold text-brand-300 hover:text-white hover:bg-slate-800 transition-all flex items-center space-x-1"
                          >
                            <span>{isRevealed ? 'Hide' : 'Reveal Model Answer'}</span>
                            {isRevealed ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                          </button>
                        )}
                      </div>
                    </div>

                    {/* Active Voice Practice Recording Panel */}
                    {(isRecording || recordedText) && (
                      <div className="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                        <div className="flex items-center justify-between text-xs">
                          <span className="font-bold flex items-center space-x-1.5">
                            <span className={`w-2 h-2 rounded-full ${isRecording ? 'bg-rose-500 animate-ping' : 'bg-emerald-400'}`} />
                            <span className="text-slate-300">
                              {isRecording ? 'Listening to your speech... speak clearly' : 'Your Practice Answer Transcript'}
                            </span>
                          </span>
                          {recordedText && (
                            <span className="text-slate-400 font-mono text-[11px]">
                              {recordedText.split(' ').filter(Boolean).length} words
                            </span>
                          )}
                        </div>
                        <p className="text-xs text-slate-200 italic font-sans leading-relaxed">
                          {recordedText || (isRecording ? 'Awaiting spoken voice...' : 'No transcript recorded.')}
                        </p>
                      </div>
                    )}

                    {/* Answer Content (Shown if not in selfTestMode or if revealed) */}
                    {isRevealed ? (
                      <div className="space-y-4 pt-2 border-t border-slate-800/60 animate-fadeIn">
                        
                        {/* Interviewer Secret Expectation Box */}
                        {q.interviewerExpectation && (
                          <div className="p-3.5 rounded-xl bg-indigo-950/30 border border-indigo-500/20 text-xs flex items-start space-x-2.5">
                            <Lightbulb className="w-4 h-4 text-indigo-400 flex-shrink-0 mt-0.5" />
                            <div>
                              <strong className="text-indigo-300 font-bold block mb-0.5">What the Interviewer Secretly Evaluates:</strong>
                              <span className="text-slate-300 leading-relaxed">{q.interviewerExpectation}</span>
                            </div>
                          </div>
                        )}

                        {/* Model Answer */}
                        <div className="space-y-1.5">
                          <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400 flex items-center space-x-1.5">
                            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                            <span>Recommended Model Answer</span>
                          </h4>
                          <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800 text-xs sm:text-sm text-slate-200 leading-relaxed whitespace-pre-line font-normal">
                            {q.modelAnswer}
                          </div>
                        </div>

                        {/* Key Bullet Points for Rapid Recall */}
                        {q.keyBulletPoints && q.keyBulletPoints.length > 0 && (
                          <div className="space-y-1.5">
                            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400">
                              Key Takeaways for Mental Recall:
                            </h4>
                            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                              {q.keyBulletPoints.map((bp, bidx) => (
                                <div key={bidx} className="flex items-start space-x-2 text-xs text-slate-300 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800/70">
                                  <span className="w-1.5 h-1.5 rounded-full bg-brand-400 mt-1.5 flex-shrink-0" />
                                  <span>{bp}</span>
                                </div>
                              ))}
                            </div>
                          </div>
                        )}

                        {/* Common Pitfalls & Follow-ups */}
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 pt-1">
                          {q.commonPitfalls && q.commonPitfalls.length > 0 && (
                            <div className="p-3 rounded-xl bg-rose-950/20 border border-rose-500/20 text-xs space-y-1">
                              <span className="font-bold text-rose-300 flex items-center space-x-1">
                                <AlertTriangle className="w-3.5 h-3.5 text-rose-400" />
                                <span>Pitfalls that cause negative rating:</span>
                              </span>
                              <ul className="list-disc list-inside text-slate-300 space-y-0.5 pl-1">
                                {q.commonPitfalls.map((p, pidx) => (
                                  <li key={pidx}>{p}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                          {q.followUpQuestions && q.followUpQuestions.length > 0 && (
                            <div className="p-3 rounded-xl bg-slate-900/70 border border-slate-800 text-xs space-y-1">
                              <span className="font-bold text-brand-300 flex items-center space-x-1">
                                <ArrowRight className="w-3.5 h-3.5 text-brand-400" />
                                <span>Likely Follow-Up Questions:</span>
                              </span>
                              <ul className="list-disc list-inside text-slate-300 space-y-0.5 pl-1">
                                {q.followUpQuestions.map((fu, fuidx) => (
                                  <li key={fuidx}>{fu}</li>
                                ))}
                              </ul>
                            </div>
                          )}
                        </div>

                      </div>
                    ) : (
                      <div className="p-4 rounded-xl bg-slate-950/50 border border-dashed border-slate-800 text-center text-xs text-slate-400 flex items-center justify-between">
                        <span>Model answer is hidden in Self-Test Mode. Formulate your answer first!</span>
                        <button
                          onClick={() => toggleRevealAnswer(q.id)}
                          className="px-3 py-1 rounded-lg bg-brand-600/30 text-brand-300 border border-brand-500/30 hover:bg-brand-600/50 font-bold transition-all"
                        >
                          Reveal Answer
                        </button>
                      </div>
                    )}

                  </div>
                );
              })}
            </div>
          )}

        </div>
      )}

      {/* TAB 2: ROUND BLUEPRINT */}
      {activeTab === 'rounds' && (
        <div className="space-y-6">
          <div className="p-4 rounded-2xl bg-indigo-950/20 border border-indigo-500/20 text-xs text-indigo-300 flex items-center space-x-3">
            <Layers className="w-5 h-5 text-indigo-400 flex-shrink-0" />
            <span>
              Verified recruitment workflow for <strong>{cheatsheetData.fullName || cheatsheetData.company}</strong>. Each round acts as a filter with dedicated evaluation criteria.
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {(cheatsheetData.selectionRounds || []).map((round, idx) => (
              <div 
                key={idx}
                className="rounded-3xl glass-card border border-slate-800 p-6 space-y-4 relative flex flex-col justify-between hover:border-brand-500/30 transition-all shadow-lg"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="px-3 py-1 rounded-full text-xs font-extrabold bg-brand-500/20 text-brand-300 border border-brand-500/30">
                      {round.round}
                    </span>
                    <span className="text-xs font-mono font-semibold text-slate-400 flex items-center space-x-1">
                      <Clock className="w-3.5 h-3.5" />
                      <span>{round.duration}</span>
                    </span>
                  </div>

                  <div>
                    <h3 className="text-lg font-bold text-white font-['Outfit']">
                      {round.title}
                    </h3>
                    <p className="text-xs text-slate-400 mt-0.5">
                      Format: {round.format}
                    </p>
                  </div>

                  <div className="space-y-1.5 pt-2">
                    <h4 className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
                      Curriculum Tested:
                    </h4>
                    <div className="space-y-1">
                      {(round.topics || []).map((t, tidx) => (
                        <div key={tidx} className="flex items-start space-x-2 text-xs text-slate-300">
                          <span className="w-1.5 h-1.5 rounded-full bg-brand-400 mt-1.5 flex-shrink-0" />
                          <span>{t}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="mt-4 p-3.5 rounded-2xl bg-slate-950/80 border border-slate-800 text-xs space-y-1">
                  <span className="font-bold text-amber-300 flex items-center space-x-1">
                    <Lightbulb className="w-3.5 h-3.5 text-amber-400" />
                    <span>Insider Cutoff Advice:</span>
                  </span>
                  <p className="text-slate-300 text-[11px] leading-relaxed">
                    {round.cutoffTip}
                  </p>
                </div>
              </div>
            ))}
          </div>

          {/* Core Topics Checklist Grid */}
          {cheatsheetData.coreTopicsChecklist && (
            <div className="mt-8 space-y-4">
              <h3 className="text-xl font-bold text-white font-['Outfit'] flex items-center space-x-2">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <span>Essential Knowledge Checklist for {cheatsheetData.company}</span>
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {cheatsheetData.coreTopicsChecklist.map((categoryGroup, cidx) => (
                  <div key={cidx} className="p-5 rounded-2xl glass-card border border-slate-800 space-y-3">
                    <h4 className="text-sm font-bold text-white font-['Outfit'] text-brand-300">
                      {categoryGroup.category}
                    </h4>
                    <ul className="space-y-1.5">
                      {(categoryGroup.items || []).map((item, iidx) => (
                        <li key={iidx} className="text-xs text-slate-300 flex items-start space-x-2">
                          <Check className="w-3.5 h-3.5 text-emerald-400 mt-0.5 flex-shrink-0" />
                          <span>{item}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
              </div>
            </div>
          )}

        </div>
      )}

      {/* TAB 3: HR & BEHAVIORAL (STAR DRILLS) */}
      {activeTab === 'behavioral' && (
        <div className="space-y-6">
          <div className="p-4 rounded-2xl bg-brand-950/20 border border-brand-500/20 text-xs text-brand-300 flex items-center space-x-3">
            <Award className="w-5 h-5 text-brand-400 flex-shrink-0" />
            <span>
              Company HR and Managerial rounds evaluate culture fit, communication clarity, and situational maturity. Practice answering using the <strong>STAR method (Situation, Task, Action, Result)</strong>.
            </span>
          </div>

          <div className="space-y-6">
            {(cheatsheetData.behavioralAndHR || []).map((item, idx) => (
              <div 
                key={idx}
                className="rounded-3xl glass-card border border-slate-800 p-6 space-y-5 hover:border-slate-700 transition-all shadow-lg"
              >
                <div>
                  <span className="px-2.5 py-0.5 rounded-md text-[10px] font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30">
                    Behavioral & Culture Drill #{idx + 1}
                  </span>
                  <h3 className="text-lg font-bold text-white font-['Outfit'] mt-1">
                    "{item.question}"
                  </h3>
                  {item.strategy && (
                    <p className="text-xs text-brand-300/90 mt-1 font-medium">
                      💡 Recruiter Strategy: {item.strategy}
                    </p>
                  )}
                </div>

                {/* Model Answer */}
                <div className="space-y-1.5">
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-400">
                    Authoritative Model Spoken Answer:
                  </span>
                  <div className="p-4 rounded-2xl bg-slate-950/90 border border-slate-800 text-xs sm:text-sm text-slate-200 leading-relaxed font-normal">
                    {item.modelAnswer}
                  </div>
                </div>

                {/* STAR Breakdown */}
                {item.starFormat && (
                  <div className="space-y-2 pt-2">
                    <span className="text-xs font-bold uppercase tracking-wider text-slate-400">
                      STAR Method Architecture Breakdown:
                    </span>
                    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                      <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1">
                        <span className="text-[10px] font-extrabold uppercase px-2 py-0.5 rounded bg-blue-500/20 text-blue-300">
                          Situation
                        </span>
                        <p className="text-xs text-slate-300 pt-1 leading-relaxed">
                          {item.starFormat.situation}
                        </p>
                      </div>

                      <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1">
                        <span className="text-[10px] font-extrabold uppercase px-2 py-0.5 rounded bg-amber-500/20 text-amber-300">
                          Task
                        </span>
                        <p className="text-xs text-slate-300 pt-1 leading-relaxed">
                          {item.starFormat.task}
                        </p>
                      </div>

                      <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1">
                        <span className="text-[10px] font-extrabold uppercase px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">
                          Action (I did)
                        </span>
                        <p className="text-xs text-slate-300 pt-1 leading-relaxed">
                          {item.starFormat.action}
                        </p>
                      </div>

                      <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1">
                        <span className="text-[10px] font-extrabold uppercase px-2 py-0.5 rounded bg-purple-500/20 text-purple-300">
                          Result
                        </span>
                        <p className="text-xs text-slate-300 pt-1 leading-relaxed">
                          {item.starFormat.result}
                        </p>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* TAB 4: 60-MIN LAST MINUTE CHEAT CODES */}
      {activeTab === 'cheatcodes' && (
        <div className="space-y-6">
          <div className="p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-xs text-amber-300 flex items-center space-x-3">
            <Zap className="w-5 h-5 text-amber-400 flex-shrink-0" />
            <span>
              Review these high-priority cheat codes <strong>60 minutes before your interview</strong> with {cheatsheetData.company}.
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {(cheatsheetData.cheatCodesAndLastMinute || []).map((code, idx) => (
              <div 
                key={idx}
                className="p-5 rounded-2xl glass-card border border-slate-800 hover:border-amber-500/30 transition-all flex items-start space-x-3.5 shadow-md"
              >
                <div className="w-7 h-7 rounded-lg bg-amber-500/20 border border-amber-500/30 flex items-center justify-center text-amber-400 flex-shrink-0 text-xs font-bold">
                  {idx + 1}
                </div>
                <p className="text-xs sm:text-sm text-slate-200 leading-relaxed font-medium">
                  {code}
                </p>
              </div>
            ))}
          </div>

          {/* Interview Day Checklist Card */}
          <div className="p-6 rounded-3xl glass-panel border border-slate-800 space-y-4">
            <h3 className="text-base font-bold text-white font-['Outfit'] flex items-center space-x-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              <span>Pre-Call Checklist (15 Minutes Before Joining)</span>
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs text-slate-300">
              <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                <span className="font-bold text-white block mb-1">1. Audio & Camera Test</span>
                <span>Check mic clarity, lighting, and eliminate background noise.</span>
              </div>
              <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                <span className="font-bold text-white block mb-1">2. Clean Workspace</span>
                <span>Have a pen and blank paper ready for dry runs and SQL schemas.</span>
              </div>
              <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                <span className="font-bold text-white block mb-1">3. Resume Familiarity</span>
                <span>Be ready to justify every single library, metric, and bullet point listed.</span>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 5: CODE & SQL SNIPPETS */}
      {activeTab === 'code' && (
        <div className="space-y-6">
          <div className="p-4 rounded-2xl bg-indigo-950/20 border border-indigo-500/20 text-xs text-indigo-300 flex items-center space-x-3">
            <Code2 className="w-5 h-5 text-indigo-400 flex-shrink-0" />
            <span>
              Frequently requested implementation patterns and SQL queries for <strong>{cheatsheetData.company}</strong> coding dry-runs.
            </span>
          </div>

          <div className="space-y-6">
            {(cheatsheetData.codingSnippets || []).map((snippet, idx) => {
              const snippetId = `snippet-${idx}`;
              const isCopied = copiedCodeId === snippetId;
              return (
                <div 
                  key={idx}
                  className="rounded-3xl glass-card border border-slate-800 p-6 space-y-3 shadow-lg"
                >
                  <div className="flex items-center justify-between">
                    <div>
                      <h3 className="text-base font-bold text-white font-['Outfit']">
                        {snippet.title}
                      </h3>
                      <p className="text-xs text-slate-400 mt-0.5">
                        {snippet.explanation}
                      </p>
                    </div>

                    <button
                      onClick={() => handleCopyCode(snippetId, snippet.code)}
                      className="flex items-center space-x-1.5 px-3 py-1.5 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 text-xs font-semibold text-slate-300 hover:text-white transition-all"
                      title="Copy code to clipboard"
                    >
                      {isCopied ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5 text-slate-400" />}
                      <span>{isCopied ? 'Copied!' : 'Copy Code'}</span>
                    </button>
                  </div>

                  <div className="relative rounded-2xl bg-[#030712] border border-slate-800/80 p-4 overflow-x-auto font-mono text-xs text-emerald-300">
                    <pre className="leading-relaxed">
                      <code>{snippet.code}</code>
                    </pre>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* AI Custom Cheatsheet Generator Modal */}
      {isGeneratorOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md animate-fadeIn">
          <div className="relative w-full max-w-lg rounded-3xl glass-panel-glow p-6 sm:p-8 border border-brand-500/40 shadow-2xl space-y-6 text-left">
            
            <div className="flex items-center justify-between pb-3 border-b border-slate-800">
              <div className="flex items-center space-x-2">
                <div className="w-8 h-8 rounded-xl bg-brand-600 flex items-center justify-center text-white">
                  <Sparkles className="w-4 h-4" />
                </div>
                <div>
                  <h3 className="text-lg font-bold text-white font-['Outfit']">
                    Generate Custom Cheatsheet with AI
                  </h3>
                  <p className="text-[11px] text-slate-400">
                    Powered by Groq Llama-3.3-70b
                  </p>
                </div>
              </div>
              <button
                onClick={() => setIsGeneratorOpen(false)}
                className="p-1.5 rounded-xl text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            <form onSubmit={handleGenerateCustom} className="space-y-4">
              <div className="space-y-1.5">
                <label className="text-xs font-bold text-slate-300">
                  Target Company Name <span className="text-brand-400">*</span>
                </label>
                <input
                  type="text"
                  required
                  value={customCompanyName}
                  onChange={(e) => setCustomCompanyName(e.target.value)}
                  placeholder="e.g. Goldman Sachs, Netflix, Oracle, Razorpay, Atlassian"
                  className="w-full px-4 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm text-white placeholder-slate-500 focus:outline-none focus:border-brand-500"
                />
              </div>

              <div className="space-y-1.5">
                <label className="text-xs font-bold text-slate-300">
                  Target Role / Job Track
                </label>
                <input
                  type="text"
                  value={customRole}
                  onChange={(e) => setCustomRole(e.target.value)}
                  placeholder="e.g. Software Engineer, Frontend Engineer, Data Engineer"
                  className="w-full px-4 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm text-white placeholder-slate-500 focus:outline-none focus:border-brand-500"
                />
              </div>

              {candidateProfile && (
                <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between">
                  <div className="space-y-0.5">
                    <span className="text-xs font-bold text-white block">Tailor with My Uploaded Resume</span>
                    <span className="text-[11px] text-slate-400">
                      Include your skills ({candidateProfile.skills?.slice(0, 3).join(', ')}...) in generation
                    </span>
                  </div>
                  <input
                    type="checkbox"
                    checked={useResumeSkills}
                    onChange={(e) => setUseResumeSkills(e.target.checked)}
                    className="w-4 h-4 rounded border-slate-700 text-brand-600 focus:ring-brand-500"
                  />
                </div>
              )}

              {generationError && (
                <div className="p-3 rounded-xl bg-rose-500/10 border border-rose-500/30 text-rose-300 text-xs">
                  {generationError}
                </div>
              )}

              <div className="pt-2 flex items-center justify-end space-x-3">
                <button
                  type="button"
                  onClick={() => setIsGeneratorOpen(false)}
                  className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-400 hover:text-white"
                >
                  Cancel
                </button>

                <button
                  type="submit"
                  disabled={isGenerating || !customCompanyName.trim()}
                  className="px-6 py-2.5 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 disabled:opacity-50 text-white font-bold text-xs shadow-lg shadow-brand-500/30 flex items-center space-x-2"
                >
                  {isGenerating ? (
                    <>
                      <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                      <span>Synthesizing Cheatsheet...</span>
                    </>
                  ) : (
                    <>
                      <Sparkles className="w-3.5 h-3.5" />
                      <span>Generate with Groq AI</span>
                    </>
                  )}
                </button>
              </div>
            </form>

          </div>
        </div>
      )}

    </div>
  );
}
