/**
 * Prepwise - Main Application Controller
 * Manages interview workflow state, candidate profiles, and company cheatsheets.
 */
import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import ApiKeyModal from './components/ApiKeyModal';
import HistoryModal from './components/HistoryModal';
import LandingPage from './pages/LandingPage';
import ResumeUploadPage from './pages/ResumeUploadPage';
import InterviewSetupPage from './pages/InterviewSetupPage';
import InterviewRoomPage from './pages/InterviewRoomPage';
import ProcessingPage from './pages/ProcessingPage';
import ResultsDashboardPage from './pages/ResultsDashboardPage';
import CompanyCheatsheetPage from './pages/CompanyCheatsheetPage';
import { checkHealth, getStoredGroqKey, updateGroqKey } from './services/api';

export default function App() {
  const [currentStep, setCurrentStep] = useState('landing');
  const [groqConnected, setGroqConnected] = useState(false);
  const [isApiKeyModalOpen, setIsApiKeyModalOpen] = useState(false);
  const [isHistoryModalOpen, setIsHistoryModalOpen] = useState(false);

  // Flow State
  const [candidateProfile, setCandidateProfile] = useState(null);
  const [rawResumeText, setRawResumeText] = useState('');
  const [sessionData, setSessionData] = useState(null);
  const [initialQuestion, setInitialQuestion] = useState(null);
  const [activeCheatsheetCompany, setActiveCheatsheetCompany] = useState('TCS');
  const [interviewConfig, setInterviewConfig] = useState({
    interview_type: 'Mixed',
    difficulty: 'Medium',
    total_questions: 10,
    target_company: 'TCS',
  });
  const [completedSessionId, setCompletedSessionId] = useState(null);
  const [reportData, setReportData] = useState(null);

  useEffect(() => {
    const fetchStatus = async () => {
      const storedKey = getStoredGroqKey();
      if (storedKey) {
        try {
          const res = await updateGroqKey(storedKey);
          if (res?.success) {
            setGroqConnected(true);
            return;
          }
        } catch (e) {
          console.warn('Stored Groq key validation failed:', e);
        }
      }
      const health = await checkHealth();
      setGroqConnected(Boolean(health.groq_connected));
    };
    fetchStatus();
  }, []);


  const handleStartFromLanding = () => {
    if (!groqConnected) {
      setIsApiKeyModalOpen(true);
      return;
    }
    setCurrentStep('upload');
  };

  const handleOpenCheatsheet = (company = 'TCS') => {
    setActiveCheatsheetCompany(company);
    setCurrentStep('cheatsheet');
  };

  const handleStartCompanyInterviewFromCheatsheet = (company) => {
    setInterviewConfig(prev => ({
      ...prev,
      target_company: company
    }));

    if (candidateProfile) {
      setCurrentStep('setup');
    } else {
      if (!groqConnected) {
        setIsApiKeyModalOpen(true);
        return;
      }
      setCurrentStep('upload');
    }
  };

  const handleResumeParsed = ({ profile, rawText }) => {
    setCandidateProfile(profile);
    setRawResumeText(rawText);
    setCurrentStep('setup');
  };

  const handleInterviewStarted = (response, config) => {
    setSessionData({ session_id: response.session_id });
    setInitialQuestion(response.question);
    setInterviewConfig(config);
    setCurrentStep('interview');
  };

  const handleInterviewCompleted = (sessionId) => {
    setCompletedSessionId(sessionId);
    setCurrentStep('processing');
  };

  const handleReportReady = (report) => {
    setReportData(report);
    setCurrentStep('results');
  };

  const handleResetInterview = () => {
    setCandidateProfile(null);
    setRawResumeText('');
    setSessionData(null);
    setInitialQuestion(null);
    setCompletedSessionId(null);
    setReportData(null);
    setCurrentStep('landing');
  };

  return (
    <div className="min-h-screen bg-[#060913] text-slate-100 flex flex-col justify-between selection:bg-brand-500/30 selection:text-brand-200">
      
      {/* Top Navbar */}
      <Navbar
        groqConnected={groqConnected}
        onOpenApiKeyModal={() => setIsApiKeyModalOpen(true)}
        onOpenHistoryModal={() => setIsHistoryModalOpen(true)}
        onOpenCheatsheet={() => handleOpenCheatsheet('TCS')}
        onResetInterview={handleResetInterview}
        currentStep={currentStep}
      />

      {/* Main Flow Content */}
      <main className="flex-1">
        {currentStep === 'landing' && (
          <LandingPage 
            onStart={handleStartFromLanding} 
            onOpenHistory={() => setIsHistoryModalOpen(true)}
            onOpenCheatsheets={handleOpenCheatsheet}
            groqConnected={groqConnected}
            onOpenApiKeyModal={() => setIsApiKeyModalOpen(true)}
          />
        )}

        {currentStep === 'cheatsheet' && (
          <CompanyCheatsheetPage
            initialCompany={activeCheatsheetCompany}
            candidateProfile={candidateProfile}
            rawResumeText={rawResumeText}
            onStartCompanyInterview={handleStartCompanyInterviewFromCheatsheet}
            onBackToLanding={() => setCurrentStep('landing')}
            groqConnected={groqConnected}
            onOpenApiKeyModal={() => setIsApiKeyModalOpen(true)}
          />
        )}

        {currentStep === 'upload' && (
          <ResumeUploadPage 
            onResumeParsed={handleResumeParsed}
            groqConnected={groqConnected}
            onOpenApiKeyModal={() => setIsApiKeyModalOpen(true)}
          />
        )}

        {currentStep === 'setup' && candidateProfile && (
          <InterviewSetupPage
            candidateProfile={candidateProfile}
            rawResumeText={rawResumeText}
            onInterviewStarted={handleInterviewStarted}
            onBackToUpload={() => setCurrentStep('upload')}
            onOpenCheatsheet={handleOpenCheatsheet}
            initialCompany={interviewConfig.target_company}
            groqConnected={groqConnected}
            onOpenApiKeyModal={() => setIsApiKeyModalOpen(true)}
          />
        )}

        {currentStep === 'interview' && sessionData && initialQuestion && (
          <InterviewRoomPage
            sessionData={sessionData}
            initialQuestion={initialQuestion}
            config={interviewConfig}
            onInterviewCompleted={handleInterviewCompleted}
          />
        )}

        {currentStep === 'processing' && completedSessionId && (
          <ProcessingPage
            sessionId={completedSessionId}
            onReportReady={handleReportReady}
          />
        )}

        {currentStep === 'results' && reportData && (
          <ResultsDashboardPage
            report={reportData}
            onRestart={handleResetInterview}
          />
        )}
      </main>

      {/* Footer */}
      <footer className="w-full border-t border-slate-900 py-6 text-center text-xs text-slate-400">
        <p>
          Prepwise — Practice smarter. Interview better. • Company Placement Simulator & English Communication Drill.
        </p>
      </footer>

      {/* API Key Modal */}
      <ApiKeyModal
        isOpen={isApiKeyModalOpen}
        onClose={() => setIsApiKeyModalOpen(false)}
        onKeyUpdated={(status) => setGroqConnected(status)}
        currentStatus={groqConnected}
      />

      {/* History & Progress Modal */}
      <HistoryModal
        isOpen={isHistoryModalOpen}
        onClose={() => setIsHistoryModalOpen(false)}
      />

    </div>
  );
}
