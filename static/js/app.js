const themeToggle = document.getElementById('theme-toggle');
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('resume-file');
const fileName = document.getElementById('file-name');
const uploadForm = document.getElementById('upload-form');
const analyzeBtn = document.getElementById('analyze-btn');
const uploadSection = document.getElementById('upload-section');
const loadingSection = document.getElementById('loading-section');
const resultsSection = document.getElementById('results-section');
const analyzeAnother = document.getElementById('analyze-another');

if (localStorage.getItem('theme') === 'dark') {
    document.documentElement.classList.add('dark');
}

themeToggle.addEventListener('click', () => {
    document.documentElement.classList.toggle('dark');
    const isDark = document.documentElement.classList.contains('dark');
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
});

dropZone.addEventListener('click', () => {
    fileInput.click();
});

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        fileInput.files = files;
        fileName.textContent = files[0].name;
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        fileName.textContent = e.target.files[0].name;
    }
});

uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!fileInput.files[0]) {
        alert('Please select a resume file');
        return;
    }
    
    const formData = new FormData();
    formData.append('resume', fileInput.files[0]);
    
    const jobDescription = document.getElementById('job-description').value;
    if (jobDescription) {
        formData.append('job_description', jobDescription);
    }
    
    analyzeBtn.disabled = true;
    uploadSection.classList.add('hidden');
    loadingSection.classList.remove('hidden');
    
    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        displayResults(data);
        
        loadingSection.classList.add('hidden');
        resultsSection.classList.remove('hidden');
    } catch (error) {
        console.error('Error:', error);
        alert('Error analyzing resume: ' + error.message);
        loadingSection.classList.add('hidden');
        uploadSection.classList.remove('hidden');
        analyzeBtn.disabled = false;
    }
});

analyzeAnother.addEventListener('click', () => {
    resultsSection.classList.add('hidden');
    uploadSection.classList.remove('hidden');
    analyzeBtn.disabled = false;
    fileInput.value = '';
    fileName.textContent = '';
    document.getElementById('job-description').value = '';
});

function displayResults(data) {
    animateScore('overall-score', 'overall-progress', data.overall_score);
    animateScore('ats-score', 'ats-progress', data.ats_compatibility.score);
    animateScore('quality-score', 'quality-progress', data.content_quality.overall_quality_score);
    
    if (data.job_match) {
        document.getElementById('job-match-section').classList.remove('hidden');
        document.getElementById('match-score').textContent = data.job_match.compatibility_score + '%';
        document.getElementById('skill-match').textContent = data.job_match.skill_match_percentage.toFixed(0) + '%';
        
        if (data.job_match.missing_skills && data.job_match.missing_skills.length > 0) {
            const container = document.getElementById('missing-skills-container');
            container.innerHTML = `
                <h4 class="font-semibold text-gray-700 dark:text-gray-300 mb-2">Missing Skills</h4>
                <div class="flex flex-wrap gap-2">
                    ${data.job_match.missing_skills.slice(0, 10).map(skill => 
                        `<span class="px-3 py-1 bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200 rounded-full text-sm">${skill}</span>`
                    ).join('')}
                </div>
            `;
        }
    } else {
        document.getElementById('job-match-section').classList.add('hidden');
    }
    
    displaySkillChart(data.skill_analysis.skill_distribution);
    displayKeywords(data.skill_analysis.keywords);
    displayATSDetails(data.ats_compatibility);
    displayQualityDetails(data.content_quality);
    displaySuggestions(data);
}

function animateScore(scoreId, progressId, value) {
    const scoreElement = document.getElementById(scoreId);
    const progressElement = document.getElementById(progressId);
    
    let current = 0;
    const increment = value / 50;
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= value) {
            current = value;
            clearInterval(timer);
        }
        scoreElement.textContent = Math.round(current);
        progressElement.style.width = current + '%';
    }, 20);
}

function displaySkillChart(skillDistribution) {
    const ctx = document.getElementById('skill-chart').getContext('2d');
    
    const categories = Object.keys(skillDistribution);
    const counts = categories.map(cat => skillDistribution[cat].length);
    
    if (window.skillChart) {
        window.skillChart.destroy();
    }
    
    window.skillChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: categories,
            datasets: [{
                label: 'Skills Found',
                data: counts,
                backgroundColor: [
                    'rgba(59, 130, 246, 0.8)',
                    'rgba(16, 185, 129, 0.8)',
                    'rgba(245, 158, 11, 0.8)',
                    'rgba(139, 92, 246, 0.8)',
                    'rgba(239, 68, 68, 0.8)',
                    'rgba(236, 72, 153, 0.8)',
                    'rgba(14, 165, 233, 0.8)',
                    'rgba(34, 197, 94, 0.8)'
                ],
                borderColor: [
                    'rgba(59, 130, 246, 1)',
                    'rgba(16, 185, 129, 1)',
                    'rgba(245, 158, 11, 1)',
                    'rgba(139, 92, 246, 1)',
                    'rgba(239, 68, 68, 1)',
                    'rgba(236, 72, 153, 1)',
                    'rgba(14, 165, 233, 1)',
                    'rgba(34, 197, 94, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1,
                        color: document.documentElement.classList.contains('dark') ? '#e5e7eb' : '#374151'
                    },
                    grid: {
                        color: document.documentElement.classList.contains('dark') ? '#374151' : '#e5e7eb'
                    }
                },
                x: {
                    ticks: {
                        color: document.documentElement.classList.contains('dark') ? '#e5e7eb' : '#374151'
                    },
                    grid: {
                        display: false
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}

function displayKeywords(keywords) {
    const container = document.getElementById('keywords-container');
    
    if (!keywords || keywords.length === 0) {
        container.innerHTML = '<p class="text-gray-500 dark:text-gray-400">No keywords found</p>';
        return;
    }
    
    container.innerHTML = keywords.slice(0, 20).map(kw => 
        `<div class="keyword-tag">${kw.word} <span class="text-xs opacity-75">(${kw.count})</span></div>`
    ).join('');
}

function displayATSDetails(ats) {
    const container = document.getElementById('ats-details');
    
    let html = '<div class="space-y-4">';
    
    if (ats.issues && ats.issues.length > 0) {
        html += '<div><h4 class="font-semibold text-red-600 dark:text-red-400 mb-2">Issues Found</h4>';
        ats.issues.forEach(issue => {
            html += `<div class="issue-item issue-high"><p class="text-gray-800 dark:text-gray-200">${issue}</p></div>`;
        });
        html += '</div>';
    }
    
    if (ats.warnings && ats.warnings.length > 0) {
        html += '<div><h4 class="font-semibold text-yellow-600 dark:text-yellow-400 mb-2">Warnings</h4>';
        ats.warnings.forEach(warning => {
            html += `<div class="issue-item issue-medium"><p class="text-gray-800 dark:text-gray-200">${warning}</p></div>`;
        });
        html += '</div>';
    }
    
    if (ats.issues.length === 0 && ats.warnings.length === 0) {
        html += '<div class="issue-item issue-low"><p class="text-gray-800 dark:text-gray-200">✓ No major ATS compatibility issues found!</p></div>';
    }
    
    html += `<div class="mt-4 p-4 bg-gray-100 dark:bg-gray-700 rounded-lg">
        <p class="text-sm text-gray-700 dark:text-gray-300"><strong>Readability Score:</strong> ${ats.readability}/100</p>
    </div></div>`;
    
    container.innerHTML = html;
}

function displayQualityDetails(quality) {
    const container = document.getElementById('quality-details');
    
    let html = '<div class="space-y-4">';
    
    if (quality.passive_voice_count > 0) {
        html += `<div class="issue-item issue-medium">
            <p class="font-semibold text-gray-800 dark:text-gray-200">Passive Voice Detected (${quality.passive_voice_count} instances)</p>
            <p class="text-sm text-gray-600 dark:text-gray-400 mt-1">Consider using active voice for stronger impact</p>
        </div>`;
    }
    
    if (quality.buzzword_count > 0) {
        html += `<div class="issue-item issue-medium">
            <p class="font-semibold text-gray-800 dark:text-gray-200">Buzzwords Found: ${quality.buzzwords.join(', ')}</p>
            <p class="text-sm text-gray-600 dark:text-gray-400 mt-1">Replace with specific, measurable achievements</p>
        </div>`;
    }
    
    if (quality.repetitive_terms && quality.repetitive_terms.length > 0) {
        html += `<div class="issue-item issue-low">
            <p class="font-semibold text-gray-800 dark:text-gray-200">Repetitive Terms</p>
            <p class="text-sm text-gray-600 dark:text-gray-400 mt-1">
                ${quality.repetitive_terms.slice(0, 5).map(t => `${t.word} (${t.count}x)`).join(', ')}
            </p>
        </div>`;
    }
    
    html += `<div class="p-4 bg-gray-100 dark:bg-gray-700 rounded-lg">
        <p class="text-sm text-gray-700 dark:text-gray-300">
            <strong>Readability:</strong> ${quality.readability_score.level} 
            (Flesch Score: ${quality.readability_score.flesch_reading_ease})
        </p>
    </div></div>`;
    
    container.innerHTML = html;
}

function displaySuggestions(data) {
    const container = document.getElementById('suggestions-container');
    
    let suggestions = [];
    
    if (data.content_quality.suggestions) {
        suggestions = suggestions.concat(data.content_quality.suggestions);
    }
    
    if (data.job_match && data.job_match.suggestions) {
        suggestions = suggestions.concat(data.job_match.suggestions);
    }
    
    if (suggestions.length === 0) {
        container.innerHTML = '<p class="text-gray-500 dark:text-gray-400">No major suggestions - your resume looks great!</p>';
        return;
    }
    
    let html = '<div class="space-y-3">';
    suggestions.forEach((suggestion, index) => {
        const severityClass = suggestion.severity === 'high' ? 'issue-high' : 
                             suggestion.severity === 'medium' ? 'issue-medium' : 'issue-low';
        
        html += `<div class="issue-item ${severityClass} fade-in" style="animation-delay: ${index * 0.1}s">
            <div class="flex items-start">
                <div class="flex-1">
                    <p class="font-semibold text-gray-800 dark:text-gray-200">${suggestion.category || 'Suggestion'}</p>
                    <p class="text-sm text-gray-700 dark:text-gray-300 mt-1">${suggestion.message}</p>
                    ${suggestion.example ? `<p class="text-xs text-gray-600 dark:text-gray-400 mt-2 italic">${suggestion.example}</p>` : ''}
                    ${suggestion.action ? `<p class="text-xs text-gray-600 dark:text-gray-400 mt-2"><strong>Action:</strong> ${suggestion.action}</p>` : ''}
                </div>
            </div>
        </div>`;
    });
    html += '</div>';
    
    container.innerHTML = html;
}
