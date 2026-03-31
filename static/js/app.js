// Global State Management
let State = {
    taskId: '', plan: null, history: [], finalResults: [], ws: null,
    stage: 0, 
    user: localStorage.getItem('username') || null, 
    role: localStorage.getItem('role'), 
    token: localStorage.getItem('token'),
    tasks: [], searchQuery: '', statusFilter: 'all', currentPage: 1, pageSize: 10,
    dashboardTimer: null,
    workshopFlow: [], 
    allMaterials: [],
    materialQuery: '',
    allKnowledge: [],
    kbQuery: '',
    // Execution Review State
    viewerIndex: -1 
};

const UI = {
    toast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        if (!container) return;
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `<span>${message}</span>`;
        container.appendChild(toast);
        setTimeout(() => { toast.style.opacity = '0'; setTimeout(() => toast.remove(), 500); }, 4000);
    },
    confirm(message, onConfirm) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `<div class="card" style="width:400px; text-align:center"><h3>Confirm</h3><p>${message}</p><div class="flex-row" style="justify-content:center"><button class="btn btn-outline" id="modal-cancel">Cancel</button><button class="btn btn-blue" id="modal-confirm" style="background:var(--danger)">Confirm</button></div></div>`;
        document.body.appendChild(overlay);
        overlay.querySelector('#modal-cancel').onclick = () => overlay.remove();
        overlay.querySelector('#modal-confirm').onclick = () => { onConfirm(); overlay.remove(); };
    },
    prompt(title, fields, onConfirm) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `<div class="card" style="width:400px">
            <h3 style="margin-top:0">${title}</h3>
            <div id="prompt-fields-container">
                ${fields.map(f => `<div style="margin-bottom:16px; text-align:left">
                    <label style="font-size:12px; font-weight:700; color:var(--text-secondary); display:block; margin-bottom:4px">${f.label}</label>
                    ${f.type === 'select' 
                        ? `<select id="prompt-${f.id}" style="width:100%">${f.options.map(o => `<option value="${o.value}">${o.label}</option>`).join('')}</select>`
                        : `<input type="${f.type}" id="prompt-${f.id}" placeholder="${f.placeholder}" style="width:100%">`
                    }
                </div>`).join('')}
            </div>
            <div class="flex-row" style="justify-content:flex-end; gap:8px; margin-top:24px">
                <button class="btn btn-outline" id="prompt-cancel">Cancel</button>
                <button class="btn btn-blue" id="prompt-confirm">Submit</button>
            </div>
        </div>`;
        document.body.appendChild(overlay);
        overlay.querySelector('#prompt-cancel').onclick = () => overlay.remove();
        overlay.querySelector('#prompt-confirm').onclick = () => {
            const values = {};
            fields.forEach(f => values[f.id] = document.getElementById(`prompt-${f.id}`).value);
            onConfirm(values);
            overlay.remove();
        };
    }
};

const MissionView = {
    render() {
        const viewport = document.getElementById('mission-viewport');
        if (!viewport) return;
        this.stopTimer();
        if (State.stage === 0) {
            if (!document.getElementById('mission-header')) {
                viewport.innerHTML = `<div id="mission-header"></div><div id="mission-body"></div><div id="mission-footer"></div>`;
            }
            this.renderDashboardBase();
            this.loadDashboardData();
            State.dashboardTimer = setInterval(() => this.loadDashboardData(true), 5000);
        } else {
            viewport.innerHTML = `<div id="stepper-region"></div><div id="stage-region"></div>`;
            this.renderStepper();
            this.renderCurrentStage();
        }
    },
    renderDashboardBase() {
        const h = document.getElementById('mission-header'), b = document.getElementById('mission-body'), f = document.getElementById('mission-footer');
        if (!h || !b || !f || h.innerHTML !== "") return;
        h.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="list"></i><h2>Mission Control</h2></div><div class="search-wrapper"><input type="text" id="taskSearch" placeholder="Search mission..." value="${State.searchQuery}"></div><div class="filter-controls"><select id="statusFilter"><option value="all">All</option><option value="planning">Planning</option><option value="ready">Ready</option><option value="running">Running</option><option value="completed">Completed</option></select></div><button class="btn btn-blue btn-header" onclick="State.stage=1; MissionView.render()"><i data-lucide="plus"></i> New</button></div>`;
        b.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th style="width:120px">ID</th><th>Goal</th><th style="width:100px">Group</th><th style="width:100px">Creator</th><th style="width:120px">Status</th><th style="width:180px">Actions</th></tr></thead><tbody id="task-table-body"><tr><td colspan="6" style="text-align:center; padding:40px; color:var(--text-muted)">Loading missions...</td></tr></tbody></table></div>`;
        f.innerHTML = `<div class="pagination" id="task-pagination"></div>`;
        document.getElementById('taskSearch').oninput = (e) => { State.searchQuery = e.target.value; State.currentPage = 1; this.renderTable(); };
        document.getElementById('statusFilter').onchange = (e) => { State.statusFilter = e.target.value; State.currentPage = 1; this.renderTable(); };
        lucide.createIcons({ props: { query: '#mission-header' } });
    },
    stopTimer() { if (State.dashboardTimer) { clearInterval(State.dashboardTimer); State.dashboardTimer = null; } },
    renderStepper() {
        const nodes = [{id:1, label:'CONFIG'}, {id:2, label:'STRATEGY'}, {id:3, label:'EXECUTE'}, {id:4, label:'VALIDATE'}];
        document.getElementById('stepper-region').innerHTML = `<div class="workflow-nav"><button class="btn btn-outline" onclick="MissionLogic.goBack()"><i data-lucide="arrow-left"></i> BACK</button><div style="flex:1; display:flex; justify-content:flex-end; gap:20px">${nodes.map(n => `<div class="nav-node ${State.stage===n.id?'active':''} ${State.stage>n.id?'done':''}"><div class="node-circle">${n.id}</div><div class="system-status">${n.label}</div></div>`).join('')}</div></div>`;
        lucide.createIcons({ props: { query: '#stepper-region' } });
    },
    async loadDashboardData(silent = false) {
        try {
            const res = await fetch('/tasks', { headers: Auth.getHeaders() });
            if (res.status === 401) { Auth.logout(); return; }
            State.tasks = await res.json();
            this.renderTable();
        } catch(e) {}
    },
    renderTable() {
        const body = document.getElementById('task-table-body'), pag = document.getElementById('task-pagination');
        if (!body) return;
        let filtered = State.tasks.filter(t => (t.goal.toLowerCase().includes(State.searchQuery.toLowerCase()) || t.id.includes(State.searchQuery)) && (State.statusFilter === 'all' || t.status === State.statusFilter));
        const total = filtered.length;
        if (total === 0) {
            body.innerHTML = `<tr><td colspan="6" style="text-align:center; padding:60px; color:var(--text-muted)"><div style="margin-bottom:12px"><i data-lucide="package-open" style="width:40px; height:40px; opacity:0.3"></i></div>No missions found. Click "New" to start.</td></tr>`;
            if (pag) pag.innerHTML = '';
            lucide.createIcons({ props: { query: '#task-table-body' } });
            return;
        }
        const totalPages = Math.ceil(total / State.pageSize) || 1, start = (State.currentPage - 1) * State.pageSize, end = Math.min(start + State.pageSize, total), pageData = filtered.slice(start, start + State.pageSize);
        body.innerHTML = pageData.map(t => `<tr><td>${t.id.substring(0,8)}...</td><td style="font-weight:600">${t.goal}</td><td><span class="badge" style="background:#f1f5f9; color:#475569">${t.group}</span></td><td>${t.creator}</td><td><span class="badge ${t.status==='completed'?'badge-green':(t.status==='ready'?'badge-orange':'badge-blue')}">${t.status}</span></td><td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Open" onclick="MissionLogic.openTask('${t.id}')"><i data-lucide="external-link"></i></button>${['ready','failed','planning'].includes(t.status) ? `<button class="btn btn-outline btn-icon-only" title="Regenerate" onclick="MissionLogic.replanTask('${t.id}')"><i data-lucide="rotate-cw"></i></button>` : ''}<button class="btn btn-red-outline btn-icon-only" title="Delete" onclick="MissionLogic.deleteTask('${t.id}')"><i data-lucide="trash-2"></i></button></div></td></tr>`).join('');
        pag.innerHTML = `<span class="page-info">Showing <strong>${start+1}-${end}</strong> of <strong>${total}</strong></span><div style="display:flex; gap:8px"><button class="page-btn" onclick="State.currentPage--; MissionView.renderTable()" ${State.currentPage===1?'disabled':''}>Prev</button><button class="page-btn" onclick="State.currentPage++; MissionView.renderTable()" ${State.currentPage===totalPages?'disabled':''}>Next</button></div>`;
        lucide.createIcons({ props: { query: '#task-table-body' } });
    },
    renderCurrentStage() {
        const reg = document.getElementById('stage-region');
        if (!reg) return;
        switch(State.stage) {
            case 1: reg.innerHTML = `
                <div class="card form-card">
                    <h3>Initialize Mission</h3>
                    <div class="form-group">
                        <label>Target URL</label>
                        <input type="text" id="urlInput" value="http://10.160.13.190" style="width:100%">
                    </div>
                    <div class="form-group">
                        <label>Target Group</label>
                        <select id="groupSelect" style="width:100%"></select>
                    </div>
                    <div class="form-group">
                        <label>Mission Goal</label>
                        <textarea id="goalInput" placeholder="Describe..." style="width:100%; height:120px"></textarea>
                    </div>
                    <div class="form-group">
                        <label>Generation Mode</label>
                        <div style="display:flex; gap:16px; margin-top:8px">
                            <label style="display:flex; align-items:center; gap:8px; cursor:pointer; text-transform:none"><input type="radio" name="genMode" value="fuzzy" checked style="width:auto; margin:0"> <span>Fuzzy (Faster)</span></label>
                            <label style="display:flex; align-items:center; gap:8px; cursor:pointer; text-transform:none"><input type="radio" name="genMode" value="precise" style="width:auto; margin:0"> <span>Precise (Search KB)</span></label>
                        </div>
                    </div>
                    <div style="margin-top:24px; display:flex; align-items:center; gap:10px; padding:12px; background:var(--background); border-radius:var(--radius-md)">
                        <input type="checkbox" id="publicToggle" style="width:18px; height:18px; margin:0; cursor:pointer">
                        <label for="publicToggle" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Make Public</label>
                    </div>
                    <button class="btn btn-blue" style="width:100%; margin-top:32px; height:48px; justify-content:center" onclick="MissionLogic.createNewTask()"><i data-lucide="zap"></i> Start Orchestration</button>
                </div>`; break;
            case 2: 
                if (!State.plan) reg.innerHTML = `<div class="card" style="text-align:center; padding:80px"><div class="spinner" style="margin:0 auto"></div><p style="margin-top:20px; font-weight:600">AI is thinking...</p><button class="btn btn-outline" style="margin-top:30px; font-size:12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="refresh-cw"></i> Stuck? Force Re-trigger</button></div>`;
                else reg.innerHTML = `<div class="card" style="max-width:1000px; margin:0 auto; padding:32px"><div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px"><h3 style="margin:0">Audit Execution Strategy</h3><button class="btn btn-outline" style="font-size:12px; padding:8px 12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="rotate-cw"></i> Regenerate</button></div><div class="strategy-list" id="plan-steps-container">${State.plan.steps.map((s, i) => `<div class="strategy-item"><div class="move-actions"><button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, -1)" ${i === 0 ? 'disabled' : ''}><i data-lucide="chevron-up"></i></button><button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, 1)" ${i === State.plan.steps.length - 1 ? 'disabled' : ''}><i data-lucide="chevron-down"></i></button></div><div class="step-num">${i + 1}</div><div class="step-input-box"><textarea oninput="MissionLogic.updateStep(${i}, this.value)">${s.description}</textarea></div><div class="step-actions"><button class="action-icon-btn delete" onclick="MissionLogic.removeStep(${i})"><i data-lucide="trash-2"></i></button></div></div>`).join('')}</div><div class="add-step-dash" onclick="MissionLogic.addStep()"><i data-lucide="plus-circle"></i> Add Custom Step</div><button class="btn btn-blue" style="width:100%; margin-top:32px; height:52px; justify-content:center" onclick="MissionLogic.dispatchToMQ()"><i data-lucide="play"></i> Confirm & Start</button></div>`;
                break;
            case 3: 
                reg.innerHTML = `
                    <div class="execution-container">
                        <div class="execution-logger">
                            <div class="logger-header">EXECUTION LOGS</div>
                            <div id="ws-logs" class="log-scroll"></div>
                        </div>
                        <div class="execution-viewer">
                            <img id="screenshot" class="viewer-img" src="">
                            <div id="worker-loader" class="loading-overlay"><div class="spinner"></div></div>
                            
                            <div class="viewer-nav">
                                <button class="nav-arrow" id="viewer-prev" onclick="MissionLogic.viewHistoryImage(-1)" disabled><i data-lucide="chevron-left"></i></button>
                                <span class="viewer-counter" id="viewer-counter">Live</span>
                                <button class="nav-arrow" id="viewer-next" onclick="MissionLogic.viewHistoryImage(1)" disabled><i data-lucide="chevron-right"></i></button>
                            </div>
                        </div>
                    </div>`; break;
            case 4: 
                const historyHtml = State.history.map((h, i) => `
                    <div class="review-step">
                        <div class="review-header"><span class="step-num">${i + 1}</span><strong style="color:var(--primary)">${h.action}</strong><small style="margin-left:auto; color:var(--text-muted)">${h.timestamp}</small></div>
                        <div style="font-size:13px; margin:8px 0; color:var(--text-secondary); line-height:1.5"><strong>Plan:</strong> ${h.desc}<br>${h.thought ? `<div style="margin-top:8px; padding:8px; background:rgba(0,112,243,0.05); border-radius:4px; font-style:italic; font-size:12px; color:var(--text-muted)"><i data-lucide="brain" style="width:12px; height:12px; vertical-align:middle; margin-right:4px"></i> ${h.thought}</div>` : ''}</div>
                        ${h.screenshot ? `<img src="data:image/png;base64,${h.screenshot}" class="review-img">` : ''}
                    </div>`).join('');
                reg.innerHTML = `<div class="card" style="max-width:1000px; margin:0 auto; padding:32px"><div style="text-align:center; margin-bottom:32px"><div style="color:var(--success); font-size:48px; margin-bottom:12px"><i data-lucide="check-circle-2" style="width:64px; height:64px"></i></div><h2 style="margin:0">MISSION COMPLETED</h2><p style="color:var(--text-muted)">Review the execution timeline below</p></div><div class="review-timeline">${historyHtml || '<p style="text-align:center; padding:40px; color:var(--text-muted)">No execution steps recorded.</p>'}</div><div style="margin-top:32px; text-align:center"><button class="btn btn-blue" style="min-width:200px" onclick="MissionLogic.goBack()">Return to Control</button></div></div>`; break;
        }
        const gs = document.getElementById('groupSelect');
        if (gs) fetch('/groups/list', { headers: Auth.getHeaders() }).then(r=>r.json()).then(data => gs.innerHTML = data.map(g=>`<option value="${g.id}">${g.name}</option>`).join(''));
        lucide.createIcons({ props: { query: '#stage-region' } });
    }
};

const MissionLogic = {
    goBack() { State.stage = 0; MissionView.render(); },
    async createNewTask() {
        const mode = document.querySelector('input[name="genMode"]:checked').value;
        const p = { url: document.getElementById('urlInput').value, goal: document.getElementById('goalInput').value, group_id: parseInt(document.getElementById('groupSelect').value), is_public: document.getElementById('publicToggle').checked, generation_mode: mode };
        const res = await (await fetch('/tasks', { method: 'POST', headers: Auth.getHeaders(), body: JSON.stringify(p) })).json();
        State.taskId = res.task_id; State.plan = null; State.stage = 0; MissionView.render(); UI.toast('Task Dispatched', 'success');
    },
    async openTask(tid) {
        const t = await (await fetch(`/tasks/${tid}`, { headers: Auth.getHeaders() })).json();
        State.taskId = t.id; State.plan = t.plan; State.stage = t.status === 'planning' ? 2 : (t.status === 'running' ? 3 : (t.status === 'completed' ? 4 : 2));
        if (t.status === 'completed') { const report = await (await fetch(`/tasks/${tid}/report`, { headers: Auth.getHeaders() })).json(); State.history = report.history || []; }
        MissionView.render();
        if (State.stage === 3 || (State.stage === 2 && t.status === 'planning')) this.connectWebSocket(tid);
    },
    async deleteTask(tid) {
        UI.confirm(`Delete mission?`, async () => {
            const res = await fetch(`/tasks/${tid}`, { method: 'DELETE', headers: Auth.getHeaders() });
            if (res.ok) { UI.toast('Deleted', 'success'); MissionView.loadDashboardData(); }
        });
    },
    async dispatchToMQ() { 
        const op = JSON.stringify(State.plan); State.stage = 0; MissionView.render(); UI.toast('Dispatched', 'success'); 
        try { const res = await fetch(`/tasks/${State.taskId}/execute`, { method: 'POST', headers: Auth.getHeaders(), body: op }); if (!res.ok) UI.toast('Failed', 'error'); } catch (e) { UI.toast('Network error', 'error'); }
    },
    async replanTask(tid) {
        UI.confirm(`Regenerate?`, async () => {
            const res = await fetch(`/tasks/${tid}/replan`, { method: 'POST', headers: Auth.getHeaders() });
            if (res.ok) { UI.toast('Triggered', 'success'); if (State.taskId === tid) { State.plan = null; State.stage = 2; MissionView.render(); this.connectWebSocket(tid); } else MissionView.loadDashboardData(); }
        });
    },
    updateStep(index, val) { State.plan.steps[index].description = val; },
    removeStep(index) { State.plan.steps.splice(index, 1); MissionView.render(); },
    addStep() { if (!State.plan) State.plan = { steps: [] }; State.plan.steps.push({ description: "New step...", expected_result: "" }); MissionView.render(); },
    moveStep(index, dir) {
        const target = index + dir; if (target < 0 || target >= State.plan.steps.length) return;
        const temp = State.plan.steps[index]; State.plan.steps[index] = State.plan.steps[target]; State.plan.steps[target] = temp;
        MissionView.render();
    },
    viewHistoryImage(dir) {
        if (State.history.length === 0) return;
        if (State.viewerIndex === -1) State.viewerIndex = State.history.length - 1;
        const next = State.viewerIndex + dir;
        if (next < 0 || next >= State.history.length) return;
        State.viewerIndex = next;
        this.updateViewerUI();
    },
    updateViewerUI() {
        const img = document.getElementById('screenshot'), counter = document.getElementById('viewer-counter'),
              prevBtn = document.getElementById('viewer-prev'), nextBtn = document.getElementById('viewer-next');
        if (!img || !counter) return;
        const isLive = State.viewerIndex === State.history.length - 1 || State.viewerIndex === -1;
        img.src = 'data:image/png;base64,' + State.history[isLive ? State.history.length-1 : State.viewerIndex].screenshot;
        counter.innerText = isLive ? "LIVE" : `STEP ${State.viewerIndex + 1}`;
        counter.style.color = isLive ? "var(--success)" : "white";
        prevBtn.disabled = State.viewerIndex <= 0 && !isLive;
        nextBtn.disabled = isLive;
        if (isLive) State.viewerIndex = -1; // Reset to live mode tracking
    },
    connectWebSocket(tid) {
        if (State.ws) State.ws.close();
        State.history = []; State.viewerIndex = -1;
        State.ws = new WebSocket(`ws://${location.host}/ws/task/${tid}?token=${State.token}`);
        State.ws.onmessage = (e) => {
            const d = JSON.parse(e.data);
            if (d.status === 'plan_generated') { State.plan = d.plan; if(State.stage===2) MissionView.render(); return; }
            const l = document.getElementById('worker-loader'), img = document.getElementById('screenshot'), logs = document.getElementById('ws-logs');
            if(l) l.remove();
            if(d.plan_step_desc) {
                State.history.push({ action: d.action, desc: d.plan_step_desc, screenshot: d.screenshot, thought: d.thought, timestamp: new Date().toLocaleTimeString() });
                if(logs) { const div = document.createElement('div'); div.className='log-entry'; div.innerHTML=`<strong>${d.action}</strong><br><small>${d.plan_step_desc}</small>`; logs.prepend(div); }
                if (State.viewerIndex === -1) this.updateViewerUI(); // Only update UI if in LIVE mode
            }
            if(d.status === 'completed') { State.stage = 4; MissionView.render(); }
        };
    }
};

const Auth = {
    getHeaders() { return { 'Authorization': `Bearer ${State.token}`, 'Content-Type': 'application/json' }; },
    showMainUI() {
        const uName = localStorage.getItem('username') || 'User';
        const userDisp = document.querySelector('.user-name');
        if (userDisp) userDisp.innerText = uName;
        const isAdmin = State.role === 'admin';
        document.querySelector('.side-btn[data-tab="tab-admin-users"]').style.display = 'flex';
        document.querySelector('.side-btn[data-tab="tab-admin-groups"]').style.display = isAdmin ? 'flex' : 'none';
        MissionView.render();
    },
    logout() { localStorage.clear(); window.location.href = "/static/login.html"; },
    async checkAIServerStatus() {
        try {
            const res = await fetch('/health/ai-server', { headers: this.getHeaders() });
            const data = await res.json();
            const dot = document.getElementById('ai-status-dot'), text = document.getElementById('ai-status-text');
            if (dot && text) { dot.className = `status-dot ${data.status}`; text.style.color = data.status === 'disconnected' ? 'var(--danger)' : 'rgba(255,255,255,0.4)'; }
        } catch (e) {}
    },
    init() { 
        if (State.token) { try { const p = JSON.parse(atob(State.token.split('.')[1])); State.user = p.sub; this.showMainUI(); this.checkAIServerStatus(); setInterval(() => this.checkAIServerStatus(), 10000); } catch (e) { this.logout(); } } else { this.logout(); } 
    }
};

const KnowledgeNav = {
    history: JSON.parse(sessionStorage.getItem('kb_history') || '[]'),
    pollingIntervals: {},
    async load() {
        const c = document.getElementById('tab-knowledge');
        c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="book-open"></i><h2>Fortinet AI Knowledge Assistant</h2></div><button class="btn btn-red-outline" style="margin-left:auto; font-size:12px" onclick="KnowledgeNav.clearSession()"><i data-lucide="trash-2"></i> Clear Chat</button></div><div class="kb-chat-container"><div id="kb-messages" class="kb-chat-messages"></div><div class="kb-chat-input-area"><input type="text" id="kb-query-input" placeholder="Ask about FOS or FIC..." onkeypress="if(event.key==='Enter') KnowledgeNav.ask()"><button class="btn btn-blue" onclick="KnowledgeNav.ask()" id="kb-send-btn"><i data-lucide="send"></i></button></div></div>`;
        lucide.createIcons({ props: { query: '#tab-knowledge' } }); this.renderHistory();
    },
    renderHistory() {
        const container = document.getElementById('kb-messages'); if (!container) return; container.innerHTML = '';
        if (this.history.length === 0) this.appendMessage('ai', 'Hello! How can I help you today?', 'welcome-msg');
        else this.history.forEach((chat, idx) => { this.appendMessage('user', chat.query, `u-${idx}`); if (chat.answer) this.appendMessage('ai', chat.answer, `a-${idx}`, chat.sources, chat.duration); else { this.appendMessage('ai', '<span class="typing-indicator">AI is searching and reranking...</span>', `a-${idx}`); if (chat.sessionId && !this.pollingIntervals[chat.sessionId]) this.pollResult(chat.sessionId, idx); } });
        container.scrollTop = container.scrollHeight;
    },
    async ask() {
        const input = document.getElementById('kb-query-input'), query = input.value.trim(); if (!query) return;
        const chatIdx = this.history.length; this.history.push({ query, answer: null, sources: null, sessionId: null, duration: null });
        this.saveToStorage(); input.value = ''; this.renderHistory();
        try { const res = await (await fetch('/knowledge/query', { method: 'POST', headers: Auth.getHeaders(), body: JSON.stringify({ query }) })).json(); this.history[chatIdx].sessionId = res.session_id; this.saveToStorage(); this.pollResult(res.session_id, chatIdx); }
        catch (e) { this.history[chatIdx].answer = "Failed to submit."; this.renderHistory(); }
    },
    pollResult(sessionId, chatIdx) {
        if (this.pollingIntervals[sessionId]) return;
        this.pollingIntervals[sessionId] = setInterval(async () => {
            try {
                const res = await (await fetch(`/knowledge/result/${sessionId}`, { headers: Auth.getHeaders() })).json();
                if (res.status === 'completed') { clearInterval(this.pollingIntervals[sessionId]); delete this.pollingIntervals[sessionId]; this.history[chatIdx].answer = res.answer; this.history[chatIdx].sources = res.sources; this.history[chatIdx].duration = res.duration; this.saveToStorage(); this.renderHistory(); }
                else if (res.status === 'failed') { clearInterval(this.pollingIntervals[sessionId]); delete this.pollingIntervals[sessionId]; this.history[chatIdx].answer = "AI Generation failed."; this.history[chatIdx].duration = res.duration; this.saveToStorage(); this.renderHistory(); }
            } catch (e) { clearInterval(this.pollingIntervals[sessionId]); delete this.pollingIntervals[sessionId]; }
        }, 3000);
    },
    saveToStorage() { sessionStorage.setItem('kb_history', JSON.stringify(this.history)); },
    clearSession() { Object.values(this.pollingIntervals).forEach(clearInterval); this.pollingIntervals = {}; this.history = []; this.saveToStorage(); this.renderHistory(); },
    appendMessage(role, text, id = null, sources = null, duration = null) {
        const container = document.getElementById('kb-messages'); if (!container) return;
        const div = document.createElement('div'); div.className = `chat-msg ${role}`; if (id) div.id = id;
        let formattedText = text; if (role === 'ai') { const codes = []; formattedText = text.replace(/```(?:\w+)?\n([\s\S]*?)```/g, (match, code) => { codes.push(code.trim()); return `__CODE_BLOCK_${codes.length - 1}__`; });
            formattedText = formattedText.replace(/\n/g, '<br>').replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/^\* (.*)/gm, '• $1');
            codes.forEach((code, i) => { formattedText = formattedText.replace(`__CODE_BLOCK_${i}__`, `<pre><code>${code}</code></pre>`); });
            formattedText = formattedText.replace(/`([^`]+)`/g, '<code>$1</code>'); } else formattedText = text.replace(/\n/g, '<br>');
        let contentHtml = `<div>${formattedText}</div>`;
        if (role === 'ai') { if (sources && sources.length > 0) contentHtml += `<div class="sources-box">${sources.map(s => `<div class="source-tag" title="${s.content}"><i data-lucide="file-text" style="width:10px; height:10px"></i>${s.file} > ${s.section}</div>`).join('')}</div>`;
            if (duration) contentHtml += `<div style="margin-top:8px; font-size:10px; color:var(--text-muted); font-style:italic; display:flex; align-items:center; gap:4px"><i data-lucide="clock" style="width:10px; height:10px"></i> Response time: ${duration}s</div>`; }
        div.innerHTML = `<div class="bubble">${contentHtml}</div>`; container.appendChild(div);
        if (role === 'ai') lucide.createIcons({ props: { query: `#${id || 'tmp'}` } }); container.scrollTop = container.scrollHeight;
    }
};

window.onload = () => { Auth.init(); };

document.querySelectorAll('.side-btn').forEach(btn => {
    btn.onclick = () => {
        const t = btn.dataset.tab; MissionView.stopTimer();
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        document.querySelectorAll('.side-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const target = (t === 'tab-task') ? document.getElementById('mission-viewport') : document.getElementById(t);
        if (target) target.classList.add('active');
        if (t === 'tab-task') { State.stage = 0; MissionView.render(); }
        else if (t === 'tab-library') loadMaterials();
        else if (t === 'tab-knowledge') KnowledgeNav.load();
        else if (t === 'tab-cases') CaseArchive.load();
        else if (t === 'tab-admin-users') AdminPanel.load('users');
        else if (t === 'tab-admin-groups') AdminPanel.load('groups');
    };
});

async function loadMaterials() {
    const c = document.getElementById('tab-library');
    c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="zap"></i><h2>Workshop</h2></div></div><div class="workshop-container"><aside class="workshop-sidebar"><div class="card" style="padding:16px; height:100%"><div class="search-wrapper" style="width:100%; margin-bottom:16px"><input type="text" id="matSearch" placeholder="Search..."></div><div id="material-list-scroll" style="overflow-y:auto"></div></div></aside><main class="workshop-canvas"><div class="canvas-header"><h3>Composer</h3><span class="badge badge-blue" id="step-count">0 Steps</span></div><div class="canvas-body" id="flow-canvas-body"></div><div class="canvas-footer"><button class="btn btn-outline" onclick="Workshop.clearFlow()">Clear</button><button class="btn btn-blue" onclick="Workshop.generateScript()">Generate</button></div></main></div>`;
    const res = await (await fetch('/get_materials', { headers: Auth.getHeaders() })).json();
    State.allMaterials = res.materials; Workshop.renderMaterials();
    document.getElementById('matSearch').oninput = (e) => { State.materialQuery = e.target.value; Workshop.renderMaterials(); };
    lucide.createIcons({ props: { query: '#tab-library' } });
}

const Workshop = {
    renderMaterials() {
        const list = document.getElementById('material-list-scroll'), filtered = State.allMaterials.filter(m => m.name.toLowerCase().includes(State.materialQuery.toLowerCase()));
        list.innerHTML = filtered.map(m => `<div class="material-mini-card" onclick="Workshop.addToFlow('${m.name}', '${m.url}')"><img src="${m.url}"><div style="font-size:12px; font-weight:700">${m.name}</div><div class="add-btn"><i data-lucide="plus"></i></div></div>`).join('');
        lucide.createIcons({ props: { query: '#material-list-scroll' } });
    },
    addToFlow(name, url) { State.workshopFlow.push({ id: Date.now(), name, url }); this.renderFlow(); },
    removeFromFlow(id) { State.workshopFlow = State.workshopFlow.filter(s => s.id !== id); this.renderFlow(); },
    clearFlow() { State.workshopFlow = []; this.renderFlow(); },
    renderFlow() {
        const canvas = document.getElementById('flow-canvas-body'), count = document.getElementById('step-count');
        count.innerText = `${State.workshopFlow.length} Steps`;
        canvas.innerHTML = State.workshopFlow.map(s => `<div class="flow-step"><img src="${s.url}"><div class="step-info">${s.name}</div><div class="remove-btn" onclick="Workshop.removeFromFlow(${s.id})"><i data-lucide="x-circle"></i></div></div>`).join('');
        lucide.createIcons({ props: { query: '#flow-canvas-body' } });
    }
};

const CaseArchive = {
    async load() {
        const c = document.getElementById('tab-cases');
        c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="archive"></i><h2>Archive</h2></div></div><div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Case ID</th><th>Actions</th></tr></thead><tbody id="case-table-body"></tbody></table></div>`;
        const res = await (await fetch('/get_scripts', { headers: Auth.getHeaders() })).json();
        document.getElementById('case-table-body').innerHTML = res.scripts.map(s => `<tr><td><strong>${s.task_id.substring(0,8)}...</strong></td><td><button class="btn btn-outline btn-icon-only"><i data-lucide="play"></i></button></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#tab-cases' } });
    }
};

const AdminPanel = {
    async load(subview = 'users') {
        const containerId = subview === 'users' ? 'tab-admin-users' : 'tab-admin-groups', c = document.getElementById(containerId);
        if (!c) return;
        const viewTitle = subview === 'users' ? 'User Management' : 'Group Management', viewIcon = subview === 'users' ? 'users' : 'layers';
        c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="${viewIcon}"></i><h2 style="margin:0">${viewTitle}</h2></div></div><div id="admin-${subview}-content"></div>`;
        if (subview === 'users') await this.renderUsers(); else await this.renderGroups();
        lucide.createIcons({ props: { query: containerId } });
    },
    async renderUsers() {
        const container = document.getElementById('admin-users-content');
        if (!container) return;
        container.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Username</th><th>Role</th><th>Groups</th><th style="width:140px">Actions</th></tr></thead><tbody id="admin-user-table-body"></tbody></table></div>`;
        let users = await (await fetch('/admin/users', { headers: Auth.getHeaders() })).json();
        document.getElementById('admin-user-table-body').innerHTML = users.map(u => `<tr><td><strong>${u.username}</strong></td><td><span class="badge ${u.role==='admin'?'badge-green':'badge-blue'}">${u.role}</span></td><td><div id="user-groups-${u.id}" style="display:flex; flex-wrap:wrap; gap:4px">${u.groups.map(g => `<span class="badge" style="background:#f1f5f9; color:#475569; padding:2px 8px">${g.name} ${u.username === State.user || State.role==='admin' ? `<span onclick="AdminPanel.removeUserFromGroup(${u.id}, ${g.id}, '${u.username}')" style="cursor:pointer; margin-left:4px; font-weight:800">&times;</span>` : ''}</span>`).join('')}</div></td><td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Password" onclick="AdminPanel.changeUserPassword(${u.id}, '${u.username}')"><i data-lucide="key"></i></button><button class="btn btn-outline btn-icon-only" title="Add Group" onclick="AdminPanel.manageUserGroups(${u.id}, '${u.username}')"><i data-lucide="plus-circle"></i></button></div></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-user-table-body' } });
    },
    async changeUserPassword(uid, uname) {
        const isMe = uname === localStorage.getItem('username'), fields = isMe ? [{ id: 'old', label: 'Current Password', type: 'password', placeholder: 'Old' }, { id: 'new', label: 'New Password', type: 'password', placeholder: 'New' }, { id: 'confirm', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }] : [{ id: 'new', label: 'New Password', type: 'password', placeholder: 'New' }, { id: 'confirm', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }];
        UI.prompt(`Update Password: ${uname}`, fields, async (vals) => {
            if (!vals.new || !vals.confirm) { UI.toast('All fields required', 'error'); return; }
            if (vals.new !== vals.confirm) { UI.toast('Passwords do not match', 'error'); return; }
            const url = isMe ? '/user/change-password' : `/admin/users/${uid}/reset-password`, body = isMe ? { old_p: vals.old, new_p: vals.new } : { new_p: vals.new };
            const res = await fetch(url, { method: 'POST', headers: Auth.getHeaders(), body: JSON.stringify(body) });
            if (res.ok) UI.toast('Password updated', 'success'); else { const d = await res.json(); UI.toast(d.detail || 'Failed', 'error'); }
        });
    },
    async manageUserGroups(uid, uname) {
        const allGroups = await (await fetch('/groups/list', { headers: Auth.getHeaders() })).json(), availableGroups = allGroups.filter(g => g.name.toLowerCase() !== 'global' && g.name.toLowerCase() !== 'default');
        UI.prompt(`Join Group: ${uname}`, [{ id: 'group_id', label: 'Select Group', type: 'select', options: availableGroups.map(g => ({ value: g.id, label: g.name })) }], async (vals) => {
            if (!vals.group_id) return;
            const res = await fetch(`/admin/groups/${vals.group_id}/users/${uid}`, { method: 'POST', headers: Auth.getHeaders() });
            if (res.ok) { UI.toast('Group added', 'success'); this.renderUsers(); } else UI.toast('Failed', 'error');
        });
    },
    async removeUserFromGroup(uid, gid, uname) {
        UI.confirm(`Remove ${uname} from group?`, async () => {
            const res = await fetch(`/admin/groups/${gid}/users/${uid}`, { method: 'DELETE', headers: Auth.getHeaders() });
            if (res.ok) { UI.toast('Group removed', 'success'); this.renderUsers(); } else UI.toast('Failed', 'error');
        });
    },
    async renderGroups() {
        const container = document.getElementById('admin-groups-content');
        if (!container) return;
        container.innerHTML = `
            <div style="padding: 24px; display: flex; justify-content: flex-end;">
                <button class="btn btn-blue" onclick="AdminPanel.createGroup()">
                    <i data-lucide="plus"></i> Create Group
                </button>
            </div>
            <div class="card" style="padding:0; overflow:hidden">
                <table>
                    <thead>
                        <tr>
                            <th>Group Name</th>
                            <th>Members</th>
                            <th style="width:100px">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="admin-group-table-body"></tbody>
                </table>
            </div>`;
        const groups = await (await fetch('/admin/groups/detail', { headers: Auth.getHeaders() })).json();
        document.getElementById('admin-group-table-body').innerHTML = groups.map(g => `
            <tr>
                <td><strong>${g.name}</strong></td>
                <td><span class="badge badge-blue">${g.users.length} Users</span></td>
                <td>
                    ${g.name !== 'Global' ? `
                        <button class="btn btn-red-outline btn-icon-only" title="Delete Group" onclick="AdminPanel.deleteGroup(${g.id}, '${g.name}')">
                            <i data-lucide="trash-2"></i>
                        </button>` : ''}
                </td>
            </tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-group-table-body' } });
    },
    async createGroup() {
        UI.prompt('Create New Group', [{ id: 'name', label: 'Group Name', type: 'text', placeholder: 'Enter name...' }], async (vals) => {
            if (!vals.name) { UI.toast('Name is required', 'error'); return; }
            const res = await fetch('/admin/groups', { 
                method: 'POST', 
                headers: Auth.getHeaders(), 
                body: JSON.stringify(vals.name) 
            });
            if (res.ok) { 
                UI.toast('Group created', 'success'); 
                this.renderGroups(); 
            } else {
                UI.toast('Failed to create group', 'error');
            }
        });
    },
    async deleteGroup(gid, name) {
        UI.confirm(`Delete group "${name}"? This will affect all members.`, async () => {
            const res = await fetch(`/admin/groups/${gid}`, { 
                method: 'DELETE', 
                headers: Auth.getHeaders() 
            });
            if (res.ok) { 
                UI.toast('Group deleted', 'success'); 
                this.renderGroups(); 
            } else {
                UI.toast('Failed to delete group', 'error');
            }
        });
    }
};
