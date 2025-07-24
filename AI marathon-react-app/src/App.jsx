import React, { useRef } from 'react';

function App() {
  const fileInputRef = useRef();

  const handleUploadClick = () => {
    fileInputRef.current.click();
  };

  return (
    <div className="split">
      <div className="left">
        <div className="avatar">
          {/* Doctor-AI avatar (SVG) */}
          <svg viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="32" cy="32" r="32" fill="#fff"/>
            <ellipse cx="32" cy="28" rx="16" ry="16" fill="#b2e0f7"/>
            <ellipse cx="32" cy="28" rx="12" ry="12" fill="#fff"/>
            <ellipse cx="32" cy="28" rx="8" ry="8" fill="#b2e0f7"/>
            <ellipse cx="32" cy="28" rx="4" ry="4" fill="#fff"/>
            <rect x="24" y="40" width="16" height="8" rx="4" fill="#185a9d"/>
            <ellipse cx="28" cy="26" rx="2" ry="2.5" fill="#185a9d"/>
            <ellipse cx="36" cy="26" rx="2" ry="2.5" fill="#185a9d"/>
            <path d="M28 34c1.5 2 6.5 2 8 0" stroke="#185a9d" strokeWidth="2" strokeLinecap="round"/>
          </svg>
        </div>
        <h2>Meet your AI Prescription Clarifier</h2>
        <div className="desc">
          Upload your prescription photo and our friendly AI will explain your medications and how to use them.
        </div>
      </div>
      <div className="right">
        <button className="upload-btn" onClick={handleUploadClick}>
          Upload Prescription Image
        </button>
        <input
          type="file"
          accept="image/*"
          ref={fileInputRef}
          style={{ display: 'none' }}
        />
        <div className="info">
          <strong>What we need:</strong> A clear photo of your prescription.<br />
          <strong>What you get:</strong>
          <ul>
            <li>Simple explanations and usage details for your medications.</li>
            <li>Get your pre-ordered drugs at the closest pharmacy.</li>
            <li>Schedule your medication reminders.</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default App; 