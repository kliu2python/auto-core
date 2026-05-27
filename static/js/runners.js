// ============================================================
// Runners Module — 3-step wizard for running test cases
// ============================================================

const MOCK_RUN_DURATION_MS = 12000;
const MOCK_LOG_LINES = [
    '> Initializing executor container...',
    '> Pulling latest executor image... OK',
    '> Connecting to browser session... OK',
    '> Loading target page...',
    '> Page loaded in 1.4s',
    '> Executing step 1: core.web.login',
    '> Authentication successful — session token acquired',
    '> Executing step 2: core.web.navigate',
    '> Navigation confirmed — URL matched expected path',
    '> Executing step 3: Assertion check',
    '> All assertions passed',
    '> Capturing final screenshot — cleaning up session',
];
const MOCK_LOG_INTERVAL_MS = Math.floor(MOCK_RUN_DURATION_MS / MOCK_LOG_LINES.length);

const Runners = {
    step: 1,

    config: {
        projectId: null,
        projectName: '',
        type: 'web',
        url: '',
        browser: 'chrome',
        mobilePlatform: 'android',
        buildFileName: '',
        // Set by the Mobile Mission modal (mirrors Generator's State.pendingMobileConfig
        // minus app_file — the Runner uses its own Build File field above for that).
        // Shape: { device_id, app, provider, platform, capabilities, device_label, app_label }
        mobileMissionConfig: null,
    },

    // Cached lookups for the mobile-mission modal (kept off Runners.config so they
    // don't get serialised with the run payload).
    _availableDevices: [],
    _predefinedApps: [],

    testCases: [],
    selectedCaseId: null,
    searchQuery: '',
    tagFilter: '',

    runStatus: 'idle', // 'idle' | 'running' | 'passed' | 'failed'
    taskId: null,

    // MOCK: progress state
    _mockPct: 0,
    _mockLogIdx: 0,
    _mockProgressTimer: null,
    _mockLogTimer: null,
    _mockStartTime: null,

    // ── Entry point ──────────────────────────────────────────
    async load() {
        const el = document.getElementById('tab-runners');
        if (!el) return;
        this._stopMockTimers();
        this.step = 1;
        this.runStatus = 'idle';
        this._mockPct = 0;
        this._mockLogIdx = 0;

        // Check for rerun from history
        if (window.RERUN_CASE_ID) {
            this.selectedCaseId = window.RERUN_CASE_ID;
            window.RERUN_CASE_ID = null;
            // We need to fetch test cases first to find the project
            try {
                const res = await Auth.fetch('/cases');
                const all = await res.json();
                const c = all.find(x => x.id === this.selectedCaseId);
                if (c) {
                    this.config.projectId = c.group_id;
                    this.config.projectName = c.group_name;
                    this.config.type = c.platform === 'web' ? 'web' : 'mobile';
                    this.config.url = c.url;
                    this.testCases = all.filter(x => x.group_name === c.group_name);
                    this.step = 2; // Go straight to step 2
                }
            } catch (e) {
                console.error("Failed to load rerun case", e);
            }
        } else {
            this.selectedCaseId = null;
            this.searchQuery = '';
            this.tagFilter = '';
        }
        this.render();
    },

    _escape(value) {
        return String(value ?? '').replace(/[&<>"']/g, ch => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;',
        }[ch]));
    },

    _jsArg(value) {
        return this._escape(JSON.stringify(String(value ?? '')));
    },

    render() {
        const el = document.getElementById('tab-runners');
        if (!el) return;
        el.innerHTML = `
            <div class="runner-wizard">
                ${this._renderStepBar()}
                <div id="runner-step-content"></div>
            </div>`;
        const content = document.getElementById('runner-step-content');
        if (this.step === 1) this._renderStep1(content);
        else if (this.step === 2) this._renderStep2(content);
        else if (this.step === 3) this._renderStep3(content);
        lucide.createIcons();
    },

    // ── Step bar ─────────────────────────────────────────────
    _renderStepBar() {
        const steps = [
            { num: 1, label: 'Environment' },
            { num: 2, label: 'Select Test' },
            { num: 3, label: 'Monitor' },
        ];
        return `
            <div class="runner-step-bar">
                ${steps.map((s, i) => `
                    <div class="runner-step-item ${this.step === s.num ? 'active' : ''} ${this.step > s.num ? 'done' : ''}">
                        <div class="runner-step-circle">
                            ${this.step > s.num
                                ? '<i data-lucide="check" style="width:14px;height:14px"></i>'
                                : s.num}
                        </div>
                        <span class="runner-step-label">${s.label}</span>
                    </div>
                    ${i < steps.length - 1
                        ? `<div class="runner-step-connector ${this.step > s.num ? 'done' : ''}"></div>`
                        : ''}
                `).join('')}
            </div>`;
    },

    // ── Step 1: Environment Setup ────────────────────────────
    _renderStep1(container) {
        const isMobile = this.config.type === 'mobile';
        const urlValue = this._escape(this.config.url);
        const buildFileName = this._escape(this.config.buildFileName);
        container.innerHTML = `
            <div style="max-width:620px; margin:32px auto">
                <div class="card" style="padding:36px; overflow:visible">
                    <div style="display:flex; align-items:center; gap:10px; margin-bottom:28px">
                        <i data-lucide="settings-2" style="color:var(--primary); width:20px; height:20px"></i>
                        <h3 style="margin:0; font-size:16px; font-weight:700; color:var(--text-primary)">Environment Setup</h3>
                    </div>

                    <div class="runner-field-group">
                        <label class="runner-field-label">Project</label>
                        <select id="runner-project-select"
                            onchange="Runners._onProjectChange(this.value, this.options[this.selectedIndex].text)"
                            style="width:100%">
                            <option value="">— Select a project —</option>
                        </select>
                    </div>

                    <div class="runner-field-group">
                        <label class="runner-field-label">Test Type</label>
                        <div class="type-toggle">
                            <button class="type-toggle-btn ${!isMobile ? 'active' : ''}"
                                onclick="Runners._setType('web')">
                                <i data-lucide="globe" style="width:14px;height:14px"></i>Web
                            </button>
                            <button class="type-toggle-btn ${isMobile ? 'active' : ''}"
                                onclick="Runners._setType('mobile')">
                                <i data-lucide="smartphone" style="width:14px;height:14px"></i>Mobile
                            </button>
                        </div>
                    </div>

                    ${!isMobile ? `
                    <div class="runner-field-group">
                        <label class="runner-field-label">Target URL</label>
                        <input type="text" id="runner-url" placeholder="https://192.168.x.x"
                            value="${urlValue}"
                            oninput="Runners.config.url = this.value"
                            style="width:100%">
                    </div>
                    <div class="runner-field-group">
                        <label class="runner-field-label">Browser</label>
                        <select id="runner-browser"
                            onchange="Runners.config.browser = this.value"
                            style="width:100%">
                            <option value="chrome"  ${this.config.browser === 'chrome'  ? 'selected' : ''}>Chrome</option>
                            <option value="firefox" ${this.config.browser === 'firefox' ? 'selected' : ''}>Firefox</option>
                            <option value="edge"    ${this.config.browser === 'edge'    ? 'selected' : ''}>Microsoft Edge</option>
                            <option value="safari"  ${this.config.browser === 'safari'  ? 'selected' : ''}>Safari</option>
                        </select>
                    </div>
                    ` : `
                    <div class="runner-field-group">
                        <label class="runner-field-label">Device &amp; Application</label>
                        <button class="btn btn-outline" style="width:100%; display:flex; align-items:center; justify-content:center; gap:8px"
                            onclick="Runners._openMobileMissionModal()">
                            <i data-lucide="settings-2" style="width:14px;height:14px"></i>
                            ${this.config.mobileMissionConfig ? 'Reconfigure Device &amp; App' : 'Configure Device &amp; App'}
                        </button>
                        ${this.config.mobileMissionConfig ? `
                            <div style="margin-top:10px; padding:10px 12px; border:1px solid var(--border); border-radius:var(--radius-sm); background:var(--bg-main); font-size:12px; color:var(--text-secondary); line-height:1.5">
                                <div><strong style="color:var(--text-primary)">${this._escape(this._providerLabel(this.config.mobileMissionConfig.provider))}</strong></div>
                                <div>Device: ${this._escape(this.config.mobileMissionConfig.device_label || this.config.mobileMissionConfig.device_id)}</div>
                                <div>App: <span style="font-family:var(--font-mono); font-size:11px">${this._escape(this.config.mobileMissionConfig.app_label || this.config.mobileMissionConfig.app)}</span></div>
                            </div>
                        ` : ''}
                    </div>
                    <div class="runner-field-group">
                        <label class="runner-field-label">Build File</label>
                        <div class="runner-upload-zone" onclick="document.getElementById('runner-build-input').click()">
                            <i data-lucide="upload-cloud" style="width:28px;height:28px;color:var(--text-muted)"></i>
                            <div class="runner-upload-text">
                                ${this.config.buildFileName
                                    ? `<strong style="color:var(--text-primary)">${buildFileName}</strong>`
                                    : 'Click to select build file'}
                            </div>
                            <div class="runner-upload-hint">
                                ${this.config.mobilePlatform === 'android' ? '.apk or .aab' : '.ipa'}
                            </div>
                        </div>
                        <input type="file" id="runner-build-input" style="display:none"
                            accept="${this.config.mobilePlatform === 'android' ? '.apk,.aab' : '.ipa'}"
                            onchange="Runners._onBuildFileSelect(this)">
                    </div>
                    `}

                    <div style="display:flex; justify-content:flex-end; margin-top:8px">
                        <button class="btn btn-blue" onclick="Runners._goToStep2()">
                            Next: Select Test&nbsp;<i data-lucide="arrow-right" style="width:14px;height:14px"></i>
                        </button>
                    </div>
                </div>
            </div>`;

        Auth.fetch('/projects').then(r => r.json()).then(projects => {
            const sel = document.getElementById('runner-project-select');
            if (!sel) return;
            sel.innerHTML = '<option value="">— Select a project —</option>' +
                projects.map(p =>
                    `<option value="${this._escape(p.id)}" ${this.config.projectId == p.id ? 'selected' : ''}>${this._escape(p.name)}</option>`
                ).join('');
        }).catch(() => {});

        lucide.createIcons();
    },

    // ── Step 2: Select Test Case ─────────────────────────────
    _renderStep2(container) {
        const filtered = this.testCases.filter(c => {
            const matchSearch = !this.searchQuery ||
                c.name.toLowerCase().includes(this.searchQuery.toLowerCase()) ||
                (c.goal || '').toLowerCase().includes(this.searchQuery.toLowerCase());
            const matchTag = !this.tagFilter || (c.tags && c.tags.includes(this.tagFilter));
            return matchSearch && matchTag && !c.is_disabled;
        });

        const allTags = [...new Set(this.testCases.flatMap(c => c.tags || []))].sort();
        const browserLabel = { chrome: 'Chrome', firefox: 'Firefox', edge: 'Edge', safari: 'Safari' }[this.config.browser] || this.config.browser;
        const typeLabel = this.config.type === 'web'
            ? 'Web'
            : (this.config.mobilePlatform === 'android' ? 'Android' : 'iOS');
        let envDetail;
        if (this.config.type === 'web') {
            envDetail = `${browserLabel} · ${this.config.url || 'No URL set'}`;
        } else {
            const mc = this.config.mobileMissionConfig;
            const buildPart = this.config.buildFileName || 'No build file';
            envDetail = mc
                ? `${mc.device_label || mc.device_id} · ${mc.app_label || mc.app} · ${buildPart}`
                : buildPart;
        }
        const projectName = this._escape(this.config.projectName);
        const searchQuery = this._escape(this.searchQuery);

        container.innerHTML = `
            <div style="margin-top:24px">
                <div class="runner-config-strip">
                    <span class="badge badge-blue">
                        <i data-lucide="folder" style="width:10px;height:10px;margin-right:4px"></i>${projectName}
                    </span>
                    <span class="badge ${this.config.type === 'web' ? 'badge-blue' : 'badge-orange'}">
                        <i data-lucide="${this.config.type === 'web' ? 'globe' : 'smartphone'}" style="width:10px;height:10px;margin-right:4px"></i>${typeLabel}
                    </span>
                    <span class="badge badge-blue" style="font-family:var(--font-mono);font-size:10px">${this._escape(envDetail)}</span>
                </div>

                <div class="filter-bar" style="margin-top:14px">
                    <div class="filter-group">
                        <input type="text" placeholder="Search test cases..."
                            id="runner-case-search"
                            class="btn-outline btn-sm" value="${searchQuery}"
                            oninput="Runners._onSearchChange(this)">
                    </div>
                    <select class="btn-outline btn-sm"
                        onchange="Runners.tagFilter=this.value; Runners._renderStep2(document.getElementById('runner-step-content'))">
                        <option value="">All Tags</option>
                        ${allTags.map(t =>
                            `<option value="${this._escape(t)}" ${this.tagFilter === t ? 'selected' : ''}>${this._escape(t)}</option>`
                        ).join('')}
                    </select>
                    <span style="margin-left:auto; font-size:12px; color:var(--text-muted); align-self:center">
                        ${filtered.length} case${filtered.length !== 1 ? 's' : ''}
                    </span>
                </div>

                <div class="card" style="padding:0; overflow:hidden; margin-top:12px; max-height:420px; overflow-y:auto">
                    ${filtered.length ? filtered.map(c => `
                        <div class="runner-case-item ${this.selectedCaseId === c.id ? 'selected' : ''}"
                            onclick="Runners._selectCase(${this._jsArg(c.id)})">
                            <div class="runner-case-radio">
                                ${this.selectedCaseId === c.id
                                    ? '<div style="width:10px;height:10px;border-radius:50%;background:white"></div>'
                                    : ''}
                            </div>
                            <div style="flex:1;min-width:0">
                                <div style="font-weight:700;font-size:14px;color:var(--text-primary)">${this._escape(c.name)}</div>
                                ${c.goal ? `<div style="font-size:12px;color:var(--text-muted);margin-top:2px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${this._escape(c.goal)}</div>` : ''}
                                <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px">
                                    <span class="badge badge-blue" style="font-size:10px;padding:2px 8px">${this._escape(c.group_name)}</span>
                                    ${(c.tags || []).map(t => `<span class="tag-badge min">${this._escape(t)}</span>`).join('')}
                                </div>
                            </div>
                        </div>
                    `).join('') : `
                        <div style="text-align:center;padding:56px 24px;color:var(--text-muted)">
                            <i data-lucide="inbox" style="width:36px;height:36px;opacity:0.3;display:block;margin:0 auto 12px"></i>
                            No test cases found for <strong>${projectName}</strong>.
                        </div>
                    `}
                </div>

                <div style="display:flex;justify-content:space-between;margin-top:20px">
                    <button class="btn btn-outline" onclick="Runners._goToStep1()">
                        <i data-lucide="arrow-left" style="width:14px;height:14px"></i>&nbsp;Back
                    </button>
                    <button class="btn btn-blue" onclick="Runners._startRun()"
                        ${!this.selectedCaseId ? 'disabled style="opacity:0.45;cursor:not-allowed"' : ''}>
                        <i data-lucide="play" style="width:14px;height:14px"></i>&nbsp;Run Test
                    </button>
                </div>
            </div>`;

        lucide.createIcons();
    },

    // ── Step 3: Monitor ──────────────────────────────────────
    _renderStep3(container) {
        const c = this.testCases.find(t => t.id === this.selectedCaseId);
        const caseName = c ? c.name : 'Unknown Test';
        const browserLabel = { chrome: 'Chrome', firefox: 'Firefox', edge: 'Edge', safari: 'Safari' }[this.config.browser] || this.config.browser;
        const typeLabel = this.config.type === 'web' ? 'Web' : (this.config.mobilePlatform === 'android' ? 'Android' : 'iOS');
        const projectName = this._escape(this.config.projectName);

        container.innerHTML = `
            <div style="margin-top:24px">
                <!-- Header -->
                <div class="card" style="padding:24px;margin-bottom:14px">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:16px">
                        <div style="min-width:0">
                            <div style="font-size:18px;font-weight:800;color:var(--text-primary);margin-bottom:8px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${this._escape(caseName)}</div>
                            <div style="display:flex;gap:8px;flex-wrap:wrap">
                                <span class="badge badge-blue">
                                    <i data-lucide="folder" style="width:10px;height:10px;margin-right:3px"></i>${projectName}
                                </span>
                                <span class="badge ${this.config.type === 'web' ? 'badge-blue' : 'badge-orange'}">
                                    <i data-lucide="${this.config.type === 'web' ? 'globe' : 'smartphone'}" style="width:10px;height:10px;margin-right:3px"></i>${typeLabel}
                                </span>
                                ${this.config.type === 'web' ? `
                                    <span class="badge badge-blue">${this._escape(browserLabel)}</span>
                                    <span class="badge badge-blue" style="font-family:var(--font-mono);font-size:10px">${this._escape(this.config.url || '—')}</span>
                                ` : `
                                    <span class="badge badge-orange">${this._escape(this.config.buildFileName || 'No build')}</span>
                                `}
                            </div>
                        </div>
                        <div id="run-status-badge" style="flex-shrink:0">${this._statusBadgeHTML('running')}</div>
                    </div>
                </div>

                <!-- Progress -->
                <div class="card" style="padding:20px 24px;margin-bottom:14px">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
                        <span style="font-size:11px;font-weight:700;color:var(--text-secondary);text-transform:uppercase;letter-spacing:0.5px">Progress</span>
                        <span id="run-pct" style="font-size:13px;font-weight:800;color:var(--text-primary);font-family:var(--font-mono)">0%</span>
                    </div>
                    <div class="runner-progress-track">
                        <div id="run-progress-fill" class="runner-progress-fill" style="width:0%"></div>
                    </div>
                    <div style="display:flex;justify-content:space-between;margin-top:8px">
                        <span id="run-status-text" style="font-size:12px;color:var(--text-muted)">Initializing...</span>
                        <span id="run-elapsed" style="font-size:12px;color:var(--text-muted);font-family:var(--font-mono)">0:00</span>
                    </div>
                </div>

                <!-- Log console -->
                <div id="runner-log-console" class="runner-log-console">
                    <div style="color:#334155;font-size:11px;padding-bottom:8px;margin-bottom:8px;border-bottom:1px solid #1e293b">
                        EXECUTION LOG&nbsp;&nbsp;·&nbsp;&nbsp;${new Date().toLocaleTimeString()}
                    </div>
                    <div id="runner-log-lines"></div>
                    <span id="runner-log-cursor" class="runner-log-cursor">▌</span>
                </div>

                <!-- Footer -->
                <div id="run-footer" style="display:flex;justify-content:space-between;align-items:center;margin-top:20px">
                    <button class="btn btn-outline" onclick="Runners._runAnother()" disabled style="opacity:0.4;cursor:not-allowed" id="run-another-btn">
                        <i data-lucide="refresh-cw" style="width:14px;height:14px"></i>&nbsp;Run Another
                    </button>
                    <button class="btn btn-red-outline" id="run-stop-btn" onclick="Runners._stopRun()">
                        <i data-lucide="square" style="width:14px;height:14px"></i>&nbsp;Stop Run
                    </button>
                </div>
            </div>`;

        lucide.createIcons();
    },

    _statusBadgeHTML(status) {
        if (status === 'running') {
            return `<span class="runner-status-badge running"><span class="runner-status-dot running"></span>RUNNING</span>`;
        } else if (status === 'passed') {
            return `<span class="runner-status-badge passed"><span class="runner-status-dot passed"></span>PASSED</span>`;
        } else {
            return `<span class="runner-status-badge failed"><span class="runner-status-dot failed"></span>FAILED</span>`;
        }
    },

    // ── Navigation ───────────────────────────────────────────
    async _goToStep2() {
        if (!this.config.projectId) { UI.toast('Please select a project', 'warning'); return; }
        if (this.config.type === 'web' && !this.config.url.trim()) { UI.toast('Please enter a target URL', 'warning'); return; }
        if (this.config.type === 'mobile' && !this.config.buildFileName) { UI.toast('Please select a build file', 'warning'); return; }

        try {
            const res = await Auth.fetch('/cases');
            const all = await res.json();
            this.testCases = all.filter(c => c.group_name === this.config.projectName);
            if (!this.testCases.some(c => c.id === this.selectedCaseId)) {
                this.selectedCaseId = null;
            }
        } catch (e) {
            UI.toast('Failed to load test cases', 'error');
            return;
        }

        this.step = 2;
        this.render();
    },

    _goToStep1() {
        this.step = 1;
        this.render();
    },

    async _startRun() {
        if (!this.selectedCaseId) { UI.toast('Please select a test case', 'warning'); return; }
        
        try {
            const res = await Auth.fetch(`/test-cases/execute-case/${this.selectedCaseId}`, { 
                method: 'POST',
                body: JSON.stringify({
                    url: this.config.url,
                    platform_config: this.config.mobileMissionConfig
                        ? JSON.stringify(this.config.mobileMissionConfig)
                        : null
                })
            });
            const data = await res.json();
            if (!res.ok || !data.run_id) throw new Error(data.detail || 'Failed to dispatch test run');
            this.taskId = data.run_id;

            this.step = 3;
            this.runStatus = 'running';
            this._mockPct = 0;
            this._mockLogIdx = 0;
            this._mockStartTime = Date.now();
            this.render();
            
            this._connectRealProgress(this.taskId);
            
        } catch (e) {
            UI.toast('Failed to start test execution', 'error');
        }
    },

    _connectRealProgress(taskId) {
        this._mockProgressTimer = setInterval(() => {
            if (this._mockStartTime) {
                const s = Math.floor((Date.now() - this._mockStartTime) / 1000);
                const elapsed = document.getElementById('run-elapsed');
                if (elapsed) elapsed.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
            }
        }, 1000);
        
        this._statusPollTimer = setInterval(async () => {
            try {
                const res = await Auth.fetch(`/test-runs/${taskId}`);
                const run = await res.json();
                if (run.status === 'running' || run.status === 'pending') {
                    this._mockPct = Math.min(95, this._mockPct + 3);
                    this._updateUIProgress();
                } else if (run.status === 'completed') {
                    this._mockPct = 100;
                    this._updateUIProgress();
                    this.reportUrl = run.report_url;
                    this._completeRun(true);
                } else if (run.status === 'failed') {
                    this.reportUrl = run.report_url;
                    this._completeRun(false, run.failure_reason || 'Execution failed');
                }
            } catch (e) {
                this._appendLog('> Waiting for executor status...', 'info');
            }
        }, 2000);
    },

    _updateUIProgress() {
        const pct = Math.round(this._mockPct);
        const fill = document.getElementById('run-progress-fill');
        const pctEl = document.getElementById('run-pct');
        const statusText = document.getElementById('run-status-text');

        if (fill) fill.style.width = this._mockPct + '%';
        if (pctEl) pctEl.textContent = pct + '%';
        if (statusText) statusText.textContent = pct < 100 ? 'Running Official Test...' : 'Generating Allure Report...';
    },

    _completeRun(success, error) {
        this._stopMockTimers();
        this.runStatus = success ? 'passed' : 'failed';

        const fill = document.getElementById('run-progress-fill');
        if (fill) { 
            fill.style.width = '100%'; 
            fill.classList.add(success ? 'done' : 'failed'); 
        }

        const statusText = document.getElementById('run-status-text');
        if (statusText) statusText.textContent = success ? 'Completed successfully' : 'Failed';

        const badge = document.getElementById('run-status-badge');
        if (badge) badge.innerHTML = this._statusBadgeHTML(this.runStatus);

        const cursor = document.getElementById('runner-log-cursor');
        if (cursor) cursor.remove();

        if (success) {
            this._appendLog('> ✓ All steps passed — Allure report generated', 'success');
            this._appendLog('> Click "Run Another" or check History to view the full report.', 'success');
        } else {
            this._appendLog(`> ✗ Run failed: ${error}`, 'error');
        }

        const anotherBtn = document.getElementById('run-another-btn');
        if (anotherBtn) { anotherBtn.disabled = false; anotherBtn.style.opacity = '1'; anotherBtn.style.cursor = 'pointer'; }

        if (success && !document.getElementById('view-allure-btn')) {
            const footer = document.getElementById('run-footer');
            const reportBtn = document.createElement('button');
            reportBtn.className = 'btn btn-blue';
            reportBtn.id = 'view-allure-btn';
            reportBtn.innerHTML = '<i data-lucide="external-link" style="width:14px;height:14px"></i>&nbsp;View Allure Report';
            reportBtn.onclick = () => {
                Auth.fetch(`/test-runs/${this.taskId}`).then(r => r.json()).then(t => {
                    if (t.report_url) window.open(t.report_url, '_blank');
                    else UI.toast('Report URL not found yet', 'warning');
                });
            };
            footer.appendChild(reportBtn);
            lucide.createIcons({ props: { query: '#run-footer' } });
        }

        const stopBtn = document.getElementById('run-stop-btn');
        if (stopBtn) stopBtn.remove();
    },

    // ── Event handlers ───────────────────────────────────────
    _selectCase(id) {
        this.selectedCaseId = id;
        this._renderStep2(document.getElementById('runner-step-content'));
    },

    _onSearchChange(input) {
        const cursor = input.selectionStart;
        this.searchQuery = input.value;
        this._renderStep2(document.getElementById('runner-step-content'));
        requestAnimationFrame(() => {
            const nextInput = document.getElementById('runner-case-search');
            if (!nextInput) return;
            nextInput.focus();
            const nextCursor = Math.min(cursor ?? nextInput.value.length, nextInput.value.length);
            nextInput.setSelectionRange(nextCursor, nextCursor);
        });
    },

    _onProjectChange(id, name) {
        const changed = String(this.config.projectId || '') !== String(id || '');
        this.config.projectId = id || null;
        this.config.projectName = (id && name !== '— Select a project —') ? name : '';
        if (changed) {
            this.selectedCaseId = null;
            this.testCases = [];
            this.searchQuery = '';
            this.tagFilter = '';
        }
    },

    _setType(type) {
        if (this.config.type !== type) {
            this.selectedCaseId = null;
        }
        this.config.type = type;
        if (type === 'web') {
            this.config.mobileMissionConfig = null;
        }
        this._renderStep1(document.getElementById('runner-step-content'));
    },

    _onBuildFileSelect(input) {
        if (input.files && input.files[0]) {
            this.config.buildFileName = input.files[0].name; // MOCK: store filename only
            this._renderStep1(document.getElementById('runner-step-content'));
        }
    },

    // ── Mobile Mission modal ─────────────────────────────────
    // Mirrors Generator's MissionLogic.showMobileConfigPopup minus the APK/IPA
    // file input (the wizard's own Build File field handles that). Saved config
    // lives on Runners.config.mobileMissionConfig and is rendered as a summary
    // beside the Configure button on Step 1. Not yet sent to the backend on run.
    _providerLabel(provider) {
        if (provider === 'gads') return 'Real Device (GADS)';
        if (provider === 'emulator_cloud') return 'Cloud Emulator';
        return provider || '';
    },

    async _openMobileMissionModal() {
        UI.toast('Fetching available mobile devices...', 'info', 'runner_fetch_devices');
        try {
            const [devicesRes, appsRes] = await Promise.all([
                Auth.fetch('/mobile/available-devices'),
                Auth.fetch('/mobile/apps'),
            ]);
            this._availableDevices = await devicesRes.json();
            const appsBody = await appsRes.json();
            this._predefinedApps = appsBody.items || [];
            UI.toast(`Found ${this._availableDevices.length} mobile devices`, 'success', 'runner_fetch_devices');
        } catch (e) {
            UI.toast('Error loading mobile devices', 'error');
            return;
        }

        const existing = this.config.mobileMissionConfig;
        const provider = existing ? existing.provider : 'emulator_cloud';

        const modalContent = `
            <div id="runner-mobile-config-modal" style="width:450px">
                <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:12px">Mobile Mission Setup</h3>

                <div class="form-group" style="margin-bottom:20px">
                    <label style="font-weight:700; color:var(--text-secondary); margin-bottom:10px; display:block">Resource Type</label>
                    <div class="platform-toggle">
                        <label class="toggle-option">
                            <input type="radio" name="runnerMobileProvider" value="emulator_cloud" ${provider === 'emulator_cloud' ? 'checked' : ''} onchange="Runners._runnerUpdateDeviceList()">
                            <span>Cloud Emulator</span>
                        </label>
                        <label class="toggle-option">
                            <input type="radio" name="runnerMobileProvider" value="gads" ${provider === 'gads' ? 'checked' : ''} onchange="Runners._runnerUpdateDeviceList()">
                            <span>Real Device (GADS)</span>
                        </label>
                    </div>
                </div>

                <div class="form-group" style="margin-bottom:16px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Device</label>
                    <select id="runner-mobile-device-select" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="Runners._runnerUpdateAppList()">
                        <option value="">-- Select Device --</option>
                    </select>
                </div>

                <div class="form-group" style="margin-bottom:24px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Application</label>
                    <select id="runner-mobile-app-select" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="Runners._runnerOnAppChange()">
                        <option value="">-- Select Application --</option>
                        <option value="custom">-- Other (Enter Custom ID) --</option>
                    </select>
                    <input type="text" id="runner-mobile-app-package" placeholder="e.g. com.fortinet.ftm" style="width:100%; padding:8px; margin-top:8px; display:none">
                </div>

                <div class="flex-row" style="justify-content:flex-end; gap:12px">
                    <button class="btn btn-outline" onclick="Runners._runnerCancelMobileConfig()">Cancel</button>
                    <button class="btn btn-blue" onclick="Runners._runnerSubmitMobileConfig()">Save Configuration</button>
                </div>
            </div>
        `;
        UI.modal(modalContent);
        this._runnerUpdateDeviceList();

        // Pre-fill from saved config if present.
        if (existing) {
            const devSel = document.getElementById('runner-mobile-device-select');
            if (devSel) {
                devSel.value = existing.device_id || '';
                this._runnerUpdateAppList();
                const appSel = document.getElementById('runner-mobile-app-select');
                const matching = (this._predefinedApps || []).some(a => a.package_id === existing.app);
                if (appSel) {
                    if (matching) {
                        appSel.value = existing.app;
                    } else if (existing.app) {
                        appSel.value = 'custom';
                    }
                    this._runnerOnAppChange();
                    if (!matching && existing.app) {
                        const customInput = document.getElementById('runner-mobile-app-package');
                        if (customInput) customInput.value = existing.app;
                    }
                }
            }
        }
    },

    _runnerUpdateDeviceList() {
        const providerEl = document.querySelector('input[name="runnerMobileProvider"]:checked');
        const select = document.getElementById('runner-mobile-device-select');
        if (!providerEl || !select) return;
        const provider = providerEl.value;
        const filtered = (this._availableDevices || []).filter(d => d.provider === provider);

        let html = '<option value="">-- Select Device --</option>';
        if (filtered.length === 0) {
            html = '<option value="">No devices available for this type</option>';
        } else {
            html += filtered.map(d =>
                `<option value="${this._escape(d.id)}">${this._escape(d.name)} (${this._escape(d.version)}) [${this._escape(String(d.platform).toUpperCase())}]</option>`
            ).join('');
        }
        select.innerHTML = html;
        this._runnerUpdateAppList();
    },

    _runnerUpdateAppList() {
        const devSelect = document.getElementById('runner-mobile-device-select');
        const appSelect = document.getElementById('runner-mobile-app-select');
        if (!devSelect || !appSelect) return;

        const device = (this._availableDevices || []).find(d => d.id === devSelect.value);
        if (!device) {
            appSelect.innerHTML = '<option value="">-- Select Device First --</option>';
            return;
        }

        const filteredApps = (this._predefinedApps || []).filter(a => a.platform === device.platform);
        let html = '<option value="">-- Select Application --</option>';
        html += filteredApps.map(a =>
            `<option value="${this._escape(a.package_id)}">${this._escape(a.name)} (${this._escape(a.package_id)})</option>`
        ).join('');
        html += '<option value="custom">-- Other (Enter Custom ID) --</option>';
        appSelect.innerHTML = html;
        this._runnerOnAppChange();
    },

    _runnerOnAppChange() {
        const select = document.getElementById('runner-mobile-app-select');
        const input = document.getElementById('runner-mobile-app-package');
        if (!select || !input) return;
        if (select.value === 'custom') {
            input.style.display = 'block';
            input.value = '';
        } else {
            input.style.display = 'none';
            input.value = select.value;
        }
    },

    _runnerCancelMobileConfig() {
        UI.closeModal();
    },

    _runnerSubmitMobileConfig() {
        const deviceId = document.getElementById('runner-mobile-device-select').value;
        const appSelect = document.getElementById('runner-mobile-app-select');
        const customInput = document.getElementById('runner-mobile-app-package');
        const provider = document.querySelector('input[name="runnerMobileProvider"]:checked').value;

        if (!deviceId) {
            UI.toast('Please select a target device', 'warning');
            return;
        }
        const appPackage = appSelect.value === 'custom' ? customInput.value.trim() : appSelect.value;
        if (!appPackage) {
            UI.toast('Please select or enter an application package', 'warning');
            return;
        }

        const device = (this._availableDevices || []).find(d => d.id === deviceId);
        if (!device) {
            UI.toast('Selected device is no longer available', 'error');
            return;
        }
        const app = (this._predefinedApps || []).find(a => a.package_id === appPackage);

        this.config.mobileMissionConfig = {
            device_id: deviceId,
            udid: device.udid || deviceId,
            appium_url: device.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            server_url: device.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            app: appPackage,
            provider: provider,
            platform: device.platform,
            device_label: `${device.name} (${device.version})`,
            app_label: app ? `${app.name} (${app.package_id})` : appPackage,
            capabilities: {
                'platformName': device.platform === 'android' ? 'Android' : 'iOS',
                'appium:udid': deviceId,
                'appium:app': appPackage,
                'appium:automationName': device.platform === 'android' ? 'UiAutomator2' : 'XCUITest',
            },
        };

        // Sync the wizard's Mobile OS dropdown to the chosen device's platform so
        // the Build File extension filter (.apk/.ipa) stays consistent.
        if (device.platform === 'android' || device.platform === 'ios') {
            this.config.mobilePlatform = device.platform;
        }

        UI.closeModal();
        UI.toast('Mobile mission configured', 'success');
        this._renderStep1(document.getElementById('runner-step-content'));
    },

    _stopRun() {
        this._stopMockTimers();
        this.runStatus = 'failed';

        const fill = document.getElementById('run-progress-fill');
        if (fill) fill.classList.add('failed');

        const badge = document.getElementById('run-status-badge');
        if (badge) badge.innerHTML = this._statusBadgeHTML('failed');

        const statusText = document.getElementById('run-status-text');
        if (statusText) statusText.textContent = 'Stopped by user';

        const cursor = document.getElementById('runner-log-cursor');
        if (cursor) cursor.remove();

        this._appendLog('> ✗ Run stopped by user', 'error');

        const anotherBtn = document.getElementById('run-another-btn');
        if (anotherBtn) { anotherBtn.disabled = false; anotherBtn.style.opacity = '1'; anotherBtn.style.cursor = 'pointer'; }

        const stopBtn = document.getElementById('run-stop-btn');
        if (stopBtn) stopBtn.remove();
    },

    _runAnother() {
        this._stopMockTimers();
        this.step = 1;
        this.selectedCaseId = null;
        this.runStatus = 'idle';
        this._mockPct = 0;
        this._mockLogIdx = 0;
        this.render();
    },

    _stopMockTimers() {
        if (this._mockProgressTimer) { clearInterval(this._mockProgressTimer); this._mockProgressTimer = null; }
        if (this._statusPollTimer) { clearInterval(this._statusPollTimer); this._statusPollTimer = null; }
        if (this._mockLogTimer) { clearInterval(this._mockLogTimer); this._mockLogTimer = null; }
    },

    _appendLog(text, type) {
        const lines = document.getElementById('runner-log-lines');
        if (!lines) return;
        const now = new Date().toTimeString().slice(0, 8);
        const color = type === 'success' ? '#4ade80' : type === 'error' ? '#f87171' : '#7dd3fc';
        const div = document.createElement('div');
        div.style.cssText = 'margin:0;line-height:1.9';
        const timestamp = document.createElement('span');
        timestamp.style.cssText = 'color:#475569;user-select:none';
        timestamp.textContent = `${now}  `;
        const line = document.createElement('span');
        line.style.color = color;
        line.textContent = text;
        div.append(timestamp, line);
        lines.appendChild(div);
        const console_ = document.getElementById('runner-log-console');
        if (console_) console_.scrollTop = console_.scrollHeight;
    },
};

window.Runners = Runners;
