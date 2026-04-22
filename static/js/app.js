// Crypto Polyfill for non-secure contexts
if (!window.crypto.randomUUID) {
    window.crypto.randomUUID = function() {
        return ([1e7]+-1e3+-4e3+-8e3+-1e11).replace(/[018]/g, c =>
            (c ^ crypto.getRandomValues(new Uint8Array(1))[0] & 15 >> c / 4).toString(16)
        );
    };
}

// Global State Management
let State = {
    taskId: '', plan: null, taskStatus: null, taskUrl: '', taskGoal: '', history: [], finalResults: [], ws: null,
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
    // Workshop State
    materialGroupFilter: 'all',
    // Execution Review State
    viewerIndex: -1,
    issues: [],
    scripts: []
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
                        : (f.type === 'file' 
                            ? `<input type="file" id="prompt-${f.id}" style="width:100%" multiple>`
                            : `<input type="${f.type}" id="prompt-${f.id}" placeholder="${f.placeholder}" style="width:100%">`
                          )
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
            fields.forEach(f => {
                const el = document.getElementById(`prompt-${f.id}`);
                if (f.type === 'file') values[f.id] = el.files;
                else values[f.id] = el.value;
            });
            onConfirm(values);
            overlay.remove();
        };
    },
    showImageDirect(url) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.style.backgroundColor = 'rgba(0,0,0,0.85)';
        overlay.innerHTML = `<div style="position:relative; max-width:95vw; max-height:95vh">
            <img src="${url}" style="max-width:100%; max-height:90vh; border-radius:8px; display:block; cursor:zoom-out">
            <button class="btn btn-icon-only" style="position:absolute; top:-40px; right:0; background:white; border-radius:50%"><i data-lucide="x"></i></button>
        </div>`;
        document.body.appendChild(overlay);
        overlay.onclick = () => overlay.remove();
        lucide.createIcons({ props: { query: '.overlay' } });
    },
    showImage(b64) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.style.backgroundColor = 'rgba(0,0,0,0.85)';
        overlay.innerHTML = `<div style="position:relative; max-width:95vw; max-height:95vh">
            <img src="data:image/png;base64,${b64}" style="max-width:100%; max-height:90vh; border-radius:8px; display:block; cursor:zoom-out">
            <button class="btn btn-icon-only" style="position:absolute; top:-40px; right:0; background:white; border-radius:50%"><i data-lucide="x"></i></button>
        </div>`;
        document.body.appendChild(overlay);
        overlay.onclick = () => overlay.remove();
        lucide.createIcons({ props: { query: '.overlay' } });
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
        h.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="list"></i><h2>Mission Control</h2></div><div class="search-wrapper"><input type="text" id="taskSearch" placeholder="Search mission..." value="${State.searchQuery}"></div><div class="filter-controls"><select id="statusFilter"><option value="all">All</option><option value="planning">Planning</option><option value="ready">Ready</option><option value="running">Running</option><option value="completed">Completed</option></select></div><button class="btn btn-blue btn-header" onclick="State.stage=1; State.taskId=''; MissionView.render()"><i data-lucide="plus"></i> New</button></div>`;
        b.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Goal</th><th style="width:100px">Group</th><th style="width:100px">Creator</th><th style="width:100px">Started</th><th style="width:100px">Finished</th><th style="width:120px">Status</th><th style="width:180px">Actions</th></tr></thead><tbody id="task-table-body"><tr><td colspan="7" style="text-align:center; padding:40px; color:var(--text-muted)">Loading missions...</td></tr></tbody></table></div>`;
        f.innerHTML = `<div class="pagination" id="task-pagination"></div>`;
        document.getElementById('taskSearch').oninput = (e) => { State.searchQuery = e.target.value; State.currentPage = 1; this.renderTable(); };
        document.getElementById('statusFilter').onchange = (e) => { State.statusFilter = e.target.value; State.currentPage = 1; this.renderTable(); };
        lucide.createIcons({ props: { query: '#mission-header' } });
    },
    stopTimer() { if (State.dashboardTimer) { clearInterval(State.dashboardTimer); State.dashboardTimer = null; } },
    renderStepper() {
        const nodes = [{id:1, label:'CONFIG'}, {id:2, label:'STRATEGY'}, {id:3, label:'EXECUTE'}, {id:4, label:'VALIDATE'}];
        document.getElementById('stepper-region').innerHTML = `
            <div class="workflow-nav">
                <button class="btn btn-outline" onclick="MissionLogic.goBack()"><i data-lucide="arrow-left"></i> BACK</button>
                <div style="flex:1; display:flex; justify-content:flex-end; gap:20px">
                    ${nodes.map(n => `
                        <div class="nav-node ${State.stage===n.id?'active':''} ${State.stage>n.id?'done':''}" 
                             onclick="MissionLogic.setStage(${n.id})" 
                             style="cursor:pointer">
                            <div class="node-circle">${n.id}</div>
                            <div class="system-status">${n.label}</div>
                        </div>`).join('')}
                </div>
            </div>`;
        lucide.createIcons({ props: { query: '#stepper-region' } });
    },
    async loadDashboardData(silent = false) {
        try {
            const res = await Auth.fetch('/tasks');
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
            body.innerHTML = `<tr><td colspan="7" style="text-align:center; padding:60px; color:var(--text-muted)"><div style="margin-bottom:12px"><i data-lucide="package-open" style="width:40px; height:40px; opacity:0.3"></i></div>No missions found. Click "New" to start.</td></tr>`;
            if (pag) pag.innerHTML = '';
            lucide.createIcons({ props: { query: '#task-table-body' } });
            return;
        }
        const totalPages = Math.ceil(total / State.pageSize) || 1, start = (State.currentPage - 1) * State.pageSize, end = Math.min(start + State.pageSize, total), pageData = filtered.slice(start, start + State.pageSize);
        
        const fmtPST = (iso) => {
            if(!iso) return '-';
            const date = new Date(iso);
            // Convert to PST (America/Los_Angeles)
            return date.toLocaleTimeString('en-US', {
                timeZone: 'America/Los_Angeles',
                hour: '2-digit',
                minute: '2-digit',
                hour12: false
            });
        };

        body.innerHTML = pageData.map(t => `<tr>
            <td style="font-weight:600">${t.goal}</td>
            <td><span class="badge" style="background:#f1f5f9; color:#475569">${t.group}</span></td>
            <td>${t.creator}</td>
            <td style="font-weight:600; font-size:13px">${fmtPST(t.started_at)}</td>
            <td style="font-weight:600; font-size:13px">${fmtPST(t.finished_at)}</td>
            <td><span class="badge ${t.status==='completed'?'badge-green':(t.status==='ready'?'badge-orange':'badge-blue')}">${t.status}</span></td>
            <td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Open" onclick="MissionLogic.openTask('${t.id}')"><i data-lucide="external-link"></i></button>${(t.is_mine || State.role === 'admin') ? `<button class="btn btn-outline btn-icon-only" style="${t.is_public ? 'color:var(--primary); border-color:var(--primary); background:rgba(0,112,243,0.1)' : ''}" title="${t.is_public ? 'Unshare' : 'Share with Group'}" onclick="MissionLogic.shareTask('${t.id}', ${!t.is_public})"><i data-lucide="${t.is_public ? 'users-2' : 'share-2'}"></i></button>` : ''}${['ready','failed','planning'].includes(t.status) ? `<button class="btn btn-outline btn-icon-only" title="Regenerate" onclick="MissionLogic.replanTask('${t.id}')"><i data-lucide="rotate-cw"></i></button>` : ''}<button class="btn btn-red-outline btn-icon-only" title="Delete" onclick="MissionLogic.deleteTask('${t.id}')"><i data-lucide="trash-2"></i></button></div></td>
        </tr>`).join('');
        
        pag.innerHTML = `<span class="page-info">Showing <strong>${start+1}-${end}</strong> of <strong>${total}</strong></span>
            <div style="display:flex; gap:8px">
                <button class="btn btn-outline btn-sm" onclick="State.currentPage--; MissionView.renderTable()" ${State.currentPage===1?'disabled':''}>Prev</button>
                <button class="btn btn-outline btn-sm" onclick="State.currentPage++; MissionView.renderTable()" ${State.currentPage===totalPages?'disabled':''}>Next</button>
            </div>`;
        lucide.createIcons({ props: { query: '#task-table-body' } });
    },
    renderCurrentStage() {
        const reg = document.getElementById('stage-region');
        if (!reg) return;
        switch(State.stage) {
            case 1: 
                const isReview = !!State.taskId;
                const loadCreds = (gid) => {
                    Auth.fetch('/credentials').then(r=>r.json()).then(creds => {
                        const sel = document.getElementById('credSelect');
                        if(!sel) return;
                        const filtered = creds.filter(c => c.group_id == gid);
                        sel.innerHTML = '<option value="">-- Manual Input --</option>' + filtered.map(c => `<option value="${c.id}" data-u="${c.username}" data-p="${c.password}" data-eu="${c.email_user}" data-ep="${c.email_pass}">${c.name} (${c.username})</option>`).join('');
                    });
                };
                
                if (!isReview) {
                    Promise.all([Auth.fetch('/groups/list'), Auth.fetch('/user/profile')]).then(async ([gr, pr]) => {
                        const allGroups = await gr.json();
                        const profile = await pr.json();
                        const gs = document.getElementById('groupSelect');
                        if(gs) {
                            const options = State.role === 'admin' ? allGroups : profile.groups;
                            gs.innerHTML = options.map(g=>`<option value="${g.id}">${g.name}</option>`).join('');
                            loadCreds(gs.value);
                            gs.onchange = (e) => loadCreds(e.target.value);
                        }
                    });
                }

                reg.innerHTML = `
                <div class="card form-card">
                    <h3>${isReview ? 'Mission Configuration' : 'Initialize Mission'}</h3>
                    <div class="form-group">
                        <label>Target URL</label>
                        <input type="text" id="urlInput" value="${isReview ? State.taskUrl : 'http://10.160.13.190'}" style="width:100%" ${isReview ? 'disabled' : ''}>
                    </div>
                    ${!isReview ? `
                    <div class="form-group">
                        <label>Target Group</label>
                        <select id="groupSelect" style="width:100%"></select>
                    </div>
                    <div class="form-group">
                        <label>Group Credentials</label>
                        <select id="credSelect" style="width:100%" onchange="MissionLogic.applyCredential(this)"></select>
                    </div>` : ''}
                    <div class="form-group">
                        <label>Mission Goal</label>
                        <textarea id="goalInput" placeholder="Describe..." style="width:100%; height:120px" ${isReview ? 'readonly' : ''}>${isReview ? State.taskGoal : ''}</textarea>
                    </div>
                    ${!isReview ? `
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
                    <button class="btn btn-blue" style="width:100%; margin-top:32px; height:48px; justify-content:center" onclick="MissionLogic.createNewTask()"><i data-lucide="zap"></i> Start Orchestration</button>` : ''}
                </div>`; break;
            case 2:
                if (!State.plan) reg.innerHTML = `<div class="card" style="text-align:center; padding:80px"><div class="spinner" style="margin:0 auto"></div><p style="margin-top:20px; font-weight:600">AI is thinking...</p><button class="btn btn-outline" style="margin-top:30px; font-size:12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="refresh-cw"></i> Stuck? Force Re-trigger</button></div>`;
                else {
                    const isCompleted = State.taskStatus === 'completed';
                    reg.innerHTML = `
                    <div class="card" style="max-width:1400px; margin:0 auto; padding:32px">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px">
                            <h3 style="margin:0">Audit Execution Strategy</h3>
                            ${!isCompleted ? `<button class="btn btn-outline" style="font-size:12px; padding:8px 12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="rotate-cw"></i> Regenerate</button>` : ''}
                        </div>
                        <div class="strategy-list" id="plan-steps-container">
                            ${State.plan.steps.map((s, i) => `
                                <div class="strategy-item">
                                    <div class="move-actions">
                                        <button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, -1)" ${(i === 0 || isCompleted) ? 'disabled' : ''}><i data-lucide="chevron-up"></i></button>
                                        <button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, 1)" ${(i === State.plan.steps.length - 1 || isCompleted) ? 'disabled' : ''}><i data-lucide="chevron-down"></i></button>
                                    </div>
                                    <div class="step-num">${i + 1}</div>
                                    <div class="step-input-box">
                                        <textarea ${isCompleted ? 'disabled' : ''} oninput="MissionLogic.updateStep(${i}, this.value)">${s.description}</textarea>
                                    </div>
                                    ${!isCompleted ? `
                                    <div class="step-actions">
                                        <button class="action-icon-btn delete" onclick="MissionLogic.removeStep(${i})"><i data-lucide="trash-2"></i></button>
                                    </div>` : ''}
                                </div>`).join('')}
                        </div>
                        ${!isCompleted ? `
                        <div class="add-step-dash" onclick="MissionLogic.addStep()"><i data-lucide="plus-circle"></i> Add Custom Step</div>
                        <button class="btn btn-blue" style="width:100%; margin-top:32px; height:52px; justify-content:center" onclick="MissionLogic.dispatchToMQ()"><i data-lucide="play"></i> Confirm & Start</button>` : ''}
                    </div>`;
                }
                break;
            case 3:
                const logsHtml = State.history.map(h => `
                    <div class="log-entry">
                        <strong>${h.action}</strong><br>
                        <small>${h.desc}</small>
                        ${h.thought ? `<div style="font-size:10px; color:var(--text-muted); margin-top:4px; font-style:italic; opacity:0.8">${h.thought}</div>` : ''}
                    </div>`).reverse().join('');

                reg.innerHTML = `
                    <div class="execution-container">
                        <div class="execution-logger">
                            <div class="logger-header">EXECUTION LOGS</div>
                            <div id="ws-logs" class="log-scroll">${logsHtml}</div>
                        </div>
                        <div class="execution-viewer">
                            <img id="screenshot" class="viewer-img" src="${State.history.length ? 'data:image/png;base64,' + State.history[State.history.length-1].screenshot : ''}" onclick="MissionLogic.zoomLiveScreenshot()" style="cursor:zoom-in">
                            <div id="worker-loader" class="loading-overlay" style="${State.history.length ? 'display:none' : ''}"><div class="spinner"></div></div>

                            <div class="viewer-nav">
                                <button class="nav-arrow" id="viewer-prev" onclick="MissionLogic.viewHistoryImage(-1)" ${State.history.length <= 1 ? 'disabled' : ''}><i data-lucide="chevron-left"></i></button>
                                <span class="viewer-counter" id="viewer-counter">Live</span>
                                <button class="nav-arrow" id="viewer-next" onclick="MissionLogic.viewHistoryImage(1)" disabled><i data-lucide="chevron-right"></i></button>
                            </div>
                        </div>
                    </div>`; break;
            case 4:
                const historyHtml = State.history.map((h, i) => `
                    <div class="review-step">
                        <div class="move-actions" style="margin-right:15px">
                            <button class="mini-move-btn" onclick="MissionLogic.moveHistoryStep(${i}, -1)" ${i === 0 ? 'disabled' : ''}><i data-lucide="chevron-up"></i></button>
                            <button class="mini-move-btn" onclick="MissionLogic.moveHistoryStep(${i}, 1)" ${i === State.history.length - 1 ? 'disabled' : ''}><i data-lucide="chevron-down"></i></button>
                        </div>
                        <div class="review-header" style="flex:1">
                            <span class="step-num">${i + 1}</span>
                            <strong style="color:var(--primary)">${h.action}</strong>
                            <small style="margin-left:auto; color:var(--text-muted)">${h.timestamp}</small>
                            ${h.has_crop ? `<button class="btn btn-outline btn-sm" onclick="MissionLogic.saveMaterial('${State.taskId}', '${h.step_num}')" style="margin-left:15px; padding:4px 8px; font-size:10px"><i data-lucide="download" style="width:10px"></i> Save Component</button>` : ''}
                            <button class="action-icon-btn delete" onclick="MissionLogic.removeHistoryStep(${i})" style="margin-left:10px"><i data-lucide="trash-2" style="width:14px"></i></button>
                        </div>
                        <div style="font-size:13px; margin:8px 0; color:var(--text-secondary); line-height:1.5">
                            <strong>Execution Result:</strong> ${h.desc}
                            ${h.thought ? `<div style="margin-top:8px; padding:8px; background:rgba(0,112,243,0.05); border-radius:4px; font-style:italic; font-size:12px; color:var(--text-muted)"><i data-lucide="brain" style="width:12px; height:12px; vertical-align:middle; margin-right:4px"></i> ${h.thought}</div>` : ''}
                        </div>
                        ${h.screenshot ? `<img src="data:image/png;base64,${h.screenshot}" class="review-img" onclick="UI.showImage('${h.screenshot}')" style="cursor:zoom-in">` : ''}
                    </div>`).join('');
                reg.innerHTML = `
                    <div class="card" style="max-width:1400px; margin:0 auto; padding:32px">
                        <div style="text-align:center; margin-bottom:32px">
                            <div style="color:var(--success); font-size:48px; margin-bottom:12px"><i data-lucide="check-circle-2" style="width:64px; height:64px"></i></div>
                            <h2 style="margin:0">MISSION COMPLETED</h2>
                            <p style="color:var(--text-muted)">Review and curate your execution timeline into a reusable Case</p>
                        </div>
                        <div class="review-timeline">${historyHtml || '<p style="text-align:center; padding:40px; color:var(--text-muted)">No execution steps recorded.</p>'}</div>
                        <div style="margin-top:32px; display:flex; gap:16px; justify-content:center">
                            <button class="btn btn-outline" style="min-width:180px" onclick="MissionLogic.goBack()">Return to Control</button>
                            <button class="btn btn-blue" style="min-width:180px" onclick="MissionLogic.saveAsCase()"><i data-lucide="archive"></i> Save as Archive Case</button>
                        </div>
                    </div>`; break;
        }        const gs = document.getElementById('groupSelect');
        if (gs) Auth.fetch('/groups/list').then(r=>r.json()).then(data => gs.innerHTML = data.map(g=>`<option value="${g.id}">${g.name}</option>`).join(''));
        lucide.createIcons({ props: { query: '#stage-region' } });
    }
};

const MissionLogic = {
    goBack() { State.stage = 0; MissionView.render(); },
    applyCredential(sel) {
        const opt = sel.options[sel.selectedIndex];
        if (!opt.value) return;
        // Logic removed: do not append credentials to goal string
        UI.toast('Credential applied for execution phase', 'info');
    },
    async createNewTask() {
        const mode = document.querySelector('input[name="genMode"]:checked').value;
        const credVal = document.getElementById('credSelect').value;
        const p = { 
            url: document.getElementById('urlInput').value, 
            goal: document.getElementById('goalInput').value, 
            group_id: parseInt(document.getElementById('groupSelect').value), 
            credential_id: credVal ? parseInt(credVal) : null,
            is_public: document.getElementById('publicToggle').checked, 
            generation_mode: mode 
        };
        
        UI.toast('Initializing mission strategy...', 'info');
        try {
            const res = await (await Auth.fetch('/tasks', { method: 'POST', body: JSON.stringify(p) })).json();
            State.taskId = res.task_id; State.plan = null; State.stage = 0; MissionView.render(); UI.toast('Task Dispatched to AI Planner', 'success');
        } catch (e) {
            UI.toast('Failed to create task: ' + e.message, 'error');
        }
    },
    async openTask(tid) {
        const t = await (await Auth.fetch(`/tasks/${tid}`)).json();
        State.taskId = t.id; State.plan = t.plan; State.taskStatus = t.status;
        State.taskUrl = t.url; State.taskGoal = t.goal;
        State.stage = t.status === 'planning' ? 2 : (t.status === 'running' ? 3 : (t.status === 'completed' ? 4 : 2));
        
        // Load report history for any task that has started
        if (['running', 'completed', 'failed'].includes(t.status)) {
            const report = await (await Auth.fetch(`/tasks/${tid}/report`)).json();
            State.history = report.history || [];
        } else {
            State.history = [];
        }
        
        MissionView.render();
        if (State.stage === 3 || (State.stage === 2 && t.status === 'planning')) this.connectWebSocket(tid);
    },
    setStage(s) { 
        if (State.taskId) {
            const runningStates = ['planning', 'running', 'ready'];
            if (runningStates.includes(State.taskStatus)) {
                UI.toast(`Mission is ${State.taskStatus}, cannot change stage.`, 'warning');
                return;
            }
            State.stage = s; MissionView.render(); 
        }
    },
    async deleteTask(tid) {
        UI.confirm(`Delete mission?`, async () => {
            const res = await Auth.fetch(`/tasks/${tid}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Deleted', 'success'); MissionView.loadDashboardData(); }
        });
    },
    async shareTask(tid, isPublic) {
        const res = await Auth.fetch(`/tasks/${tid}/share`, { 
            method: 'PUT', 
            body: JSON.stringify({ is_public: isPublic }) 
        });
        if (res.ok) { 
            UI.toast(isPublic ? 'Mission shared with group' : 'Mission unshared', 'success'); 
            MissionView.loadDashboardData(); 
        }
    },
    async dispatchToMQ() { 
        const op = JSON.stringify(State.plan); State.stage = 0; MissionView.render(); UI.toast('Dispatched', 'success'); 
        try { const res = await Auth.fetch(`/tasks/${State.taskId}/execute`, { method: 'POST', body: op }); if (!res.ok) UI.toast('Failed', 'error'); } catch (e) { UI.toast('Network error', 'error'); }
    },
    async replanTask(tid) {
        UI.confirm(`Regenerate?`, async () => {
            const res = await Auth.fetch(`/tasks/${tid}/replan`, { method: 'POST' });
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
    moveHistoryStep(index, dir) {
        const target = index + dir; if (target < 0 || target >= State.history.length) return;
        const temp = State.history[index]; State.history[index] = State.history[target]; State.history[target] = temp;
        MissionView.render();
    },
    removeHistoryStep(index) {
        State.history.splice(index, 1);
        MissionView.render();
    },
    async saveMaterial(taskId, stepNum) {
        UI.prompt('Save Component to Library', [
            { id: 'name', label: 'Component Name', type: 'text', placeholder: 'e.g. Navigation User Icon' }
        ], async (vals) => {
            if (!vals.name) return;
            try {
                const res = await Auth.fetch(`/tasks/${taskId}/steps/${stepNum}/save_material`, { 
                    method: 'POST', 
                    body: JSON.stringify({ name: vals.name }) 
                });
                if (res.ok) { UI.toast('Material added to group library', 'success'); }
                else { UI.toast('Failed to save material', 'error'); }
            } catch (e) { UI.toast('Network error', 'error'); }
        });
    },
    async saveAsCase() {
        if (State.history.length === 0) { UI.toast('No history to save', 'warning'); return; }
        
        UI.prompt('Save as Archive Case', [
            { id: 'name', label: 'Case Name', type: 'text', placeholder: 'e.g. Daily Login Check' }
        ], async (vals) => {
            if (!vals.name) return;
            try {
                const res = await Auth.fetch(`/tasks/${State.taskId}/save_case`, { 
                    method: 'POST', 
                    body: JSON.stringify({
                        name: vals.name,
                        steps: State.history.map(h => ({
                            action: h.action.split(' -> ')[0] || 'click',
                            description: h.desc,
                            step_num: h.step_num
                        }))
                    }) 
                });
                if (res.ok) {
                    UI.toast('Case archived successfully', 'success');
                    document.querySelector('.side-btn[data-tab="tab-cases"]').click();
                } else {
                    const d = await res.json();
                    UI.toast(d.detail || 'Failed to archive case', 'error');
                }
            } catch (e) { UI.toast('Network error', 'error'); }
        });
    },
    zoomLiveScreenshot() {
        const isLive = State.viewerIndex === State.history.length - 1 || State.viewerIndex === -1;
        const currentImg = State.history[isLive ? State.history.length-1 : State.viewerIndex];
        if (currentImg && currentImg.screenshot) {
            UI.showImage(currentImg.screenshot);
        }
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
        State.viewerIndex = -1;
        const protocol = location.protocol === 'https:' ? 'wss:' : 'ws:';
        State.ws = new WebSocket(`${protocol}//${location.host}/ws/task/${tid}?token=${State.token}`);
        State.ws.onmessage = (e) => {
            const d = JSON.parse(e.data);
            if (d.status === 'plan_generated') { State.plan = d.plan; if(State.stage===2) MissionView.render(); return; }
            const l = document.getElementById('worker-loader'), img = document.getElementById('screenshot'), logs = document.getElementById('ws-logs');
            if(l) l.remove();
            if(d.plan_step_desc) {
                State.history.push({ action: d.action, desc: d.plan_step_desc, screenshot: d.screenshot, thought: d.thought, timestamp: new Date().toLocaleTimeString() });
                if(logs) {
                    const div = document.createElement('div');
                    div.className='log-entry';
                    div.innerHTML=`<strong>${d.action}</strong><br><small>${d.plan_step_desc}</small>${d.thought ? `<div style="font-size:10px; color:var(--text-muted); margin-top:4px; font-style:italic; opacity:0.8">${d.thought}</div>` : ''}`;
                    logs.prepend(div);
                }
                if (State.viewerIndex === -1) this.updateViewerUI(); // Only update UI if in LIVE mode
            }
            if(d.status === 'completed') { State.stage = 4; MissionView.render(); }
        };
    }
};

const Onboarding = {
    steps: [
        { selector: '.sidebar-brand', title: 'Welcome to AUTO CORE', content: 'This is your AI-powered GUI automation hub. Let’s take a quick tour of the main features.' },
        { selector: '.side-btn[data-tab="tab-task"]', title: 'Mission Control', content: 'Create and orchestrate new automation missions here. You can define goals and watch the AI execute them in real-time.' },
        { selector: '.side-btn[data-tab="tab-library"]', title: 'Material Registry', content: 'Manage visual UI components. Capture elements from your missions and reuse them across different automation scripts.' },
        { selector: '.side-btn[data-tab="tab-knowledge"]', title: 'Knowledge Base', content: 'Upload product documentation (PDF/MD). The AI uses this "brain" to understand complex workflows and technical details.' },
        { selector: '.side-btn[data-tab="tab-credentials"]', title: 'Credentials Vault', content: 'Securely store test accounts and OTP email settings. The AI automatically fetches verification codes during login flows.' },
        { selector: '.side-btn[data-tab="tab-cases"]', title: 'Case Archive', content: 'Review and refine recorded executions into reusable automation cases. Export them as clean Python/Playwright scripts.' },
        { selector: '.side-btn[data-tab="tab-community"]', title: 'Feedback Center', content: 'Need help or found a bug? Post questions and interact with the developer team directly from here.' },
        { selector: '#user-display', title: 'Account Status', content: 'Your currently active profile and group permissions. Use the logout button to switch accounts.' }
    ],
    tabTours: {
        'tab-task': [
            { selector: '#mission-header', title: 'Create Mission', content: 'Enter a target URL and a clear goal (e.g., "Create a new user"). The AI will plan and execute the steps for you.' },
            { selector: '#task-table-body', title: 'Mission History', content: 'Track current and past missions. You can view live streams or review completed execution timelines.' }
        ],
        'tab-library': [
            { selector: '#library-group-selector', title: 'Component Filtering', content: 'Filter visual components by your authorized groups. Shared assets are available to all members of the same group.' },
            { selector: '#library-list', title: 'Visual Material', content: 'This library stores crops of UI elements. They are used for visual matching and reliable element detection.' }
        ],
        'tab-knowledge': [
            { selector: '#kb-upload-zone', title: 'Knowledge Ingestion', content: 'Drag and drop PDF or Markdown files here. The system will index them to provide context-aware automation.' },
            { selector: '#kb-file-list', title: 'Document Library', content: 'Manage your uploaded technical documents. The AI "Brain" consults these files whenever it encounters complex product logic.' }
        ],
        'tab-credentials': [
            { selector: '#cred-table-container', title: 'Secrets Management', content: 'Safely store product login credentials. You can also link OTP email accounts for automated 2FA handling.' }
        ],
        'tab-cases': [
            { selector: '#case-archive-list', title: 'Automation Scripts', content: 'A library of proven automation flows. You can run them directly in the background or view their generated Python code.' }
        ]
    },
    currentIndex: 0,
    currentTabSteps: [],
    overlay: null, highlight: null, popup: null,

    init() {
        if (localStorage.getItem('onboarding_dismissed')) return;
        setTimeout(() => this.start(), 1500);
    },

    start(steps = null) {
        this.currentIndex = 0;
        this.currentTabSteps = steps || this.steps;
        this.renderOverlay();
        this.showStep();
    },

    startTabTour(tab) {
        if (localStorage.getItem(`tour_done_${tab}`)) return;
        const steps = this.tabTours[tab];
        if (steps) {
            this.start(steps);
            localStorage.setItem(`tour_done_${tab}`, 'true');
        }
    },

    renderOverlay() {
        if (this.overlay) return;
        this.overlay = document.createElement('div'); this.overlay.className = 'tour-overlay';
        this.highlight = document.createElement('div'); this.highlight.className = 'tour-highlight';
        this.popup = document.createElement('div'); this.popup.className = 'tour-popup';
        document.body.appendChild(this.overlay); document.body.appendChild(this.highlight); document.body.appendChild(this.popup);
    },

    showStep() {
        const step = this.currentTabSteps[this.currentIndex];
        const el = document.querySelector(step.selector);
        if (!el || el.offsetParent === null) { 
            if (this.currentIndex < this.currentTabSteps.length - 1) { this.currentIndex++; this.showStep(); }
            else { this.end(); }
            return;
        }

        const rect = el.getBoundingClientRect();
        this.highlight.style.top = `${rect.top - 5}px`;
        this.highlight.style.left = `${rect.left - 5}px`;
        this.highlight.style.width = `${rect.width + 10}px`;
        this.highlight.style.height = `${rect.height + 10}px`;

        let popTop = rect.bottom + 15; let popLeft = rect.left;
        if (popTop + 200 > window.innerHeight) popTop = rect.top - 215;
        if (popLeft + 320 > window.innerWidth) popLeft = Math.max(20, window.innerWidth - 340);

        this.popup.style.top = `${popTop}px`; this.popup.style.left = `${popLeft}px`;
        this.popup.innerHTML = `
            <h3><i data-lucide="sparkles" style="width:18px; color:var(--primary)"></i> ${step.title}</h3>
            <p>${step.content}</p>
            <div class="tour-actions">
                <div class="tour-progress">${this.currentIndex + 1} / ${this.currentTabSteps.length}</div>
                <div class="tour-footer">
                    <button class="tour-btn tour-btn-text" onclick="Onboarding.dismiss()">Dismiss All</button>
                    ${this.currentIndex > 0 ? '<button class="tour-btn" onclick="Onboarding.prev()">Prev</button>' : ''}
                    <button class="tour-btn tour-btn-primary" onclick="Onboarding.next()">
                        ${this.currentIndex === this.currentTabSteps.length - 1 ? 'Got it' : 'Next'}
                    </button>
                </div>
            </div>`;
        lucide.createIcons({ props: { query: '.tour-popup' } });
        this.highlight.scrollIntoView({ behavior: 'smooth', block: 'center' });
    },

    next() {
        if (this.currentIndex < this.currentTabSteps.length - 1) { this.currentIndex++; this.showStep(); }
        else { this.end(); }
    },

    prev() { if (this.currentIndex > 0) { this.currentIndex--; this.showStep(); } },
    dismiss() { localStorage.setItem('onboarding_dismissed', 'true'); this.end(); },
    end() { if (this.overlay) { this.overlay.remove(); this.highlight.remove(); this.popup.remove(); this.overlay = null; } }
};

const Auth = {
    getHeaders() { return { 'Authorization': `Bearer ${State.token}`, 'Content-Type': 'application/json' }; },
    async fetch(url, options = {}) {
        const headers = { 'Authorization': `Bearer ${State.token}` };
        if (!(options.body instanceof FormData)) {
            headers['Content-Type'] = 'application/json';
        }
        const config = { ...options, headers: { ...headers, ...(options.headers || {}) } };
        try {
            const res = await fetch(url, config);
            if (res.status === 401) { this.logout(); throw new Error("Session expired"); }
            if (!res.ok) {
                const data = await res.json().catch(() => ({}));
                if (!options.skipToast) UI.toast(data.detail || `Error: ${res.status}`, 'error');
                throw new Error(data.detail || res.statusText);
            }
            return res;
        } catch (e) {
            if (e.message !== "Session expired" && !options.skipToast) UI.toast(e.message, 'error');
            throw e;
        }
    },
    showMainUI() {
        const uName = State.user || 'User';
        const userDisp = document.querySelector('.user-name');
        if (userDisp) userDisp.innerText = uName;

        const isAdmin = State.role === 'admin';
        console.log("Admin Check:", isAdmin, "Role:", State.role);

        const userBtn = document.querySelector('.side-btn[data-tab="tab-admin-users"]');
        const groupBtn = document.querySelector('.side-btn[data-tab="tab-admin-groups"]');
        const toolBtn = document.querySelector('.side-btn[data-tab="tab-admin-tools"]');

        if (userBtn) userBtn.style.display = isAdmin ? 'flex' : 'none';
        if (groupBtn) groupBtn.style.display = isAdmin ? 'flex' : 'none';
        if (toolBtn) toolBtn.style.display = isAdmin ? 'flex' : 'none';
        MissionView.render();
    },
    logout() { localStorage.clear(); window.location.href = "/static/login.html"; },
    async checkAIServerStatus() {
        try {
            const res = await this.fetch('/health/ai-server', { skipToast: true });
            const data = await res.json();
            const dot = document.getElementById('ai-status-dot'), text = document.getElementById('ai-status-text');
            if (dot && text) { dot.className = `status-dot ${data.status}`; text.style.color = data.status === 'disconnected' ? 'var(--danger)' : 'rgba(255,255,255,0.4)'; }
        } catch (e) {}
    },
    init() {
        if (State.token) {
            try {
                const payload = JSON.parse(atob(State.token.split('.')[1]));
                State.user = payload.sub;
                // Force sync role from token if missing or mismatched
                const tokenRole = payload.role;
                if (tokenRole) {
                    State.role = tokenRole;
                    localStorage.setItem('role', tokenRole);
                } else {
                    State.role = localStorage.getItem('role') || 'user';
                }
                console.log("Auth Init:", { user: State.user, role: State.role });
                this.showMainUI();
                Onboarding.init();
                this.checkAIServerStatus();
                setInterval(() => this.checkAIServerStatus(), 10000);
            } catch (e) { console.error("Token Init Error:", e); this.logout(); }
        } else { this.logout(); }
    }

};

const KnowledgeNav = {
    history: JSON.parse(sessionStorage.getItem('kb_history') || '[]'),
    pollingIntervals: {},
    view: 'chat', // 'chat' or 'library'
    async load() {
        const c = document.getElementById('tab-knowledge');
        c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="book-open"></i><h2>Fortinet AI Knowledge Assistant</h2></div>
            <div style="margin-left:auto; display:flex; gap:8px">
                <button class="btn ${this.view==='chat'?'btn-blue':'btn-outline'}" onclick="KnowledgeNav.view='chat'; KnowledgeNav.load()"><i data-lucide="message-square"></i> Chat</button>
                <button class="btn ${this.view==='library'?'btn-blue':'btn-outline'}" onclick="KnowledgeNav.view='library'; KnowledgeNav.load()"><i data-lucide="library"></i> Library</button>
                <button class="btn btn-red-outline" style="font-size:12px" onclick="KnowledgeNav.clearSession()"><i data-lucide="trash-2"></i> Clear Chat</button>
            </div>
        </div>
        <div id="kb-content-area"></div>`;
        
        if (this.view === 'chat') {
            document.getElementById('kb-content-area').innerHTML = `<div class="kb-chat-container"><div id="kb-messages" class="kb-chat-messages"></div><div class="kb-chat-input-area"><input type="text" id="kb-query-input" placeholder="Ask about FOS or FIC..." onkeypress="if(event.key==='Enter') KnowledgeNav.ask()"><button class="btn btn-blue" onclick="KnowledgeNav.ask()" id="kb-send-btn"><i data-lucide="send"></i></button></div></div>`;
            this.renderHistory();
        } else {
            this.renderLibrary();
        }
        lucide.createIcons({ props: { query: '#tab-knowledge' } });
    },
    async renderLibrary() {
        const container = document.getElementById('kb-content-area');
        container.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>File Name</th><th>Size</th><th>Modified</th><th style="width:100px">Actions</th></tr></thead><tbody id="kb-library-body"></tbody></table></div>`;
        const res = await (await Auth.fetch('/get_knowledge')).json();
        document.getElementById('kb-library-body').innerHTML = res.knowledge.map(f => `<tr><td><strong>${f.name}</strong></td><td>${(f.size/1024).toFixed(1)} KB</td><td>${new Date(f.modified).toLocaleDateString()}</td><td><button class="btn btn-outline btn-icon-only" onclick="KnowledgeNav.preview('${f.name}')"><i data-lucide="eye"></i></button></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#kb-library-body' } });
    },
    async preview(name) {
        const res = await (await Auth.fetch(`/read_knowledge/${name}`)).json();
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `<div class="card" style="width:800px; max-height:80vh; overflow-y:auto">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px; border-bottom:1px solid var(--border); padding-bottom:12px">
                <h3 style="margin:0">${name}</h3>
                <button class="btn btn-outline btn-icon-only" id="preview-close"><i data-lucide="x"></i></button>
            </div>
            <div style="font-size:14px; line-height:1.6; white-space:pre-wrap; font-family:var(--font-mono); background:var(--background); padding:20px; border-radius:8px">${res.content}</div>
        </div>`;
        document.body.appendChild(overlay);
        overlay.querySelector('#preview-close').onclick = () => overlay.remove();
        lucide.createIcons({ props: { query: '.overlay' } });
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
        try { const res = await (await Auth.fetch('/knowledge/query', { method: 'POST', body: JSON.stringify({ query }) })).json(); this.history[chatIdx].sessionId = res.session_id; this.saveToStorage(); this.pollResult(res.session_id, chatIdx); }
        catch (e) { this.history[chatIdx].answer = "Failed to submit."; this.renderHistory(); }
    },
    pollResult(sessionId, chatIdx) {
        if (this.pollingIntervals[sessionId]) return;
        this.pollingIntervals[sessionId] = setInterval(async () => {
            try {
                const res = await (await Auth.fetch(`/knowledge/result/${sessionId}`)).json();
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
        if (t === 'tab-task') { State.stage = 0; MissionView.render(); Onboarding.startTabTour('tab-task'); }
        else if (t === 'tab-library') { loadMaterials(); Onboarding.startTabTour('tab-library'); }
        else if (t === 'tab-knowledge') { KnowledgeNav.load(); Onboarding.startTabTour('tab-knowledge'); }
        else if (t === 'tab-credentials') { CredentialsVault.load(); Onboarding.startTabTour('tab-credentials'); }
        else if (t === 'tab-cases') { CaseArchive.load(); Onboarding.startTabTour('tab-cases'); }
        else if (t === 'tab-community') CommunityCenter.load();
        else if (t === 'tab-profile') ProfileView.load();
        else if (t === 'tab-admin-users') AdminPanel.load('users');
        else if (t === 'tab-admin-groups') AdminPanel.load('groups');
        else if (t === 'tab-admin-tools') ToolManagement.load();
    };
});

async function loadMaterials() {
    const c = document.getElementById('tab-library');
    c.innerHTML = `
        <div class="table-header-row">
            <div class="header-title-box"><i data-lucide="zap"></i><h2>Workshop</h2></div>
            <div class="filter-controls" style="margin-left:auto; display:flex; gap:12px; align-items:center">
                <div class="search-wrapper" style="width:200px; margin-bottom:0">
                    <input type="text" id="matSearch" placeholder="Search components...">
                </div>
                <select id="matGroupFilter" style="width:180px">
                    <option value="">-- Select Group --</option>
                </select>
            </div>
        </div>
        <div class="workshop-container">
            <aside class="workshop-sidebar">
                <div class="card" style="padding:0; height:100%; display:flex; flex-direction:column; position:relative">
                    <div class="workshop-tabs">
                        <button class="w-tab active" data-wtab="ui"><i data-lucide="image" style="width:14px"></i> UI</button>
                        <button class="w-tab" data-wtab="tools"><i data-lucide="wrench" style="width:14px"></i> Tool</button>
                        <button class="w-tab" data-wtab="macros"><i data-lucide="zap" style="width:14px"></i> Common</button>
                        <button class="w-tab" data-wtab="creds"><i data-lucide="key" style="width:14px"></i> Cred</button>
                    </div>
                    <div id="material-list-scroll" style="overflow-y:auto; flex:1; padding:12px"></div>
                    
                    <!-- Selective Group Overlay -->
                    <div id="group-selection-overlay" style="position:absolute; inset:0; background:rgba(255,255,255,0.9); backdrop-filter:blur(4px); z-index:100; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:20px; border-radius:var(--radius-lg)">
                        <div style="background:var(--background); width:64px; height:64px; border-radius:50%; display:flex; align-items:center; justify-content:center; margin-bottom:16px; border:1px solid var(--border)">
                            <i data-lucide="layers" style="width:32px; color:var(--text-muted)"></i>
                        </div>
                        <h4 style="margin:0 0 8px 0">Select a Group</h4>
                        <p style="font-size:12px; color:var(--text-muted); margin:0">Please select a group from the top filter to load asset library.</p>
                    </div>
                </div>
            </aside>
            <main class="workshop-canvas">
                <div class="canvas-header">
                    <div style="display:flex; align-items:center; gap:8px">
                        <i data-lucide="pen-tool" style="width:18px; color:var(--primary)"></i>
                        <h3>Mission Composer</h3>
                    </div>
                    <span class="badge badge-blue" id="step-count">0 Steps</span>
                </div>
                <div class="canvas-body" id="flow-canvas-body"></div>
                <div class="canvas-footer">
                    <button class="btn btn-outline" onclick="Workshop.clearFlow()">Clear Canvas</button>
                    <button class="btn btn-blue" onclick="Workshop.generateScript()">Generate Mission</button>
                </div>
            </main>
        </div>`;
    
    const gRes = await Auth.fetch('/groups/list');
    const gData = await gRes.json();
    
    const gsel = document.getElementById('matGroupFilter');
    gData.forEach(g => {
        const opt = document.createElement('option');
        opt.value = g.id; opt.innerText = g.name;
        gsel.appendChild(opt);
    });
    
    gsel.onchange = async (e) => { 
        State.materialGroupFilter = e.target.value; 
        const overlay = document.getElementById('group-selection-overlay');
        const list = document.getElementById('material-list-scroll');
        
        if (State.materialGroupFilter) {
            if(overlay) overlay.style.display = 'none';
            list.innerHTML = '<div style="text-align:center; padding:40px"><div class="spinner" style="margin:0 auto"></div></div>';
            const mRes = await Auth.fetch('/get_materials');
            const mData = await mRes.json();
            State.allMaterials = mData.materials;
            Workshop.renderAssets('ui'); 
        } else {
            if(overlay) overlay.style.display = 'flex';
            list.innerHTML = '';
        }
    };

    document.querySelectorAll('.w-tab').forEach(tab => {
        tab.onclick = () => {
            document.querySelectorAll('.w-tab').forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            Workshop.renderAssets(tab.dataset.wtab);
        };
    });

    document.getElementById('matSearch').oninput = (e) => { 
        State.materialQuery = e.target.value; 
        const activeTab = document.querySelector('.w-tab.active').dataset.wtab;
        Workshop.renderAssets(activeTab); 
    };
    
    if (State.materialGroupFilter && State.materialGroupFilter !== 'all') {
        gsel.dispatchEvent(new Event('change'));
    }
    
    lucide.createIcons({ props: { query: '#tab-library' } });
}

const Workshop = {
    async renderAssets(type) {
        const list = document.getElementById('material-list-scroll');
        if (!State.materialGroupFilter) {
            list.innerHTML = '<div style="text-align:center; color:var(--text-muted); padding:40px">Select a group to load assets</div>';
            return;
        }

        if (type === 'ui') {
            const filtered = State.allMaterials.filter(m => {
                const matchName = m.name.toLowerCase().includes(State.materialQuery.toLowerCase());
                const matchGroup = m.group_id == State.materialGroupFilter;
                return matchName && matchGroup;
            });
            
            list.innerHTML = filtered.map(m => `
                <div class="material-mini-card">
                    <div class="card-click-area" onclick="Workshop.addToFlow('UI Component', '${m.name}', '${m.url}')">
                        <img src="${m.url}">
                        <div style="font-size:11px; font-weight:700; margin-top:4px">${m.name}</div>
                    </div>
                    <div class="add-btn" onclick="Workshop.addToFlow('UI Component', '${m.name}', '${m.url}')"><i data-lucide="plus"></i></div>
                </div>`).join('') || '<div style="text-align:center; color:var(--text-muted); padding:20px">No components found</div>';
        } else if (type === 'tools') {
            const tools = [
                { name: 'Fetch OTP', action: 'fetch_otp', icon: 'mail', desc: 'Read verification code from email' },
                { name: 'Wait 5s', action: 'wait', icon: 'clock', desc: 'Pause execution for page loading' },
                { name: 'Scroll & Find', action: 'scroll_find', icon: 'mouse-pointer-2', desc: 'Scroll down until an element is found' },
                { name: 'Custom Input', action: 'input', icon: 'type', desc: 'Type manual text or dynamic values' }
            ];
            list.innerHTML = tools.map(t => `
                <div class="tool-mini-card" onclick="Workshop.addToFlow('Tool', '${t.name}', '${t.action}')">
                    <div style="display:flex; align-items:center; gap:10px">
                        <div class="tool-icon-box"><i data-lucide="${t.icon}"></i></div>
                        <div>
                            <div style="font-size:12px; font-weight:700">${t.name}</div>
                            <div style="font-size:10px; color:var(--text-muted)">${t.desc}</div>
                        </div>
                    </div>
                    <i data-lucide="plus" style="width:14px; color:var(--primary)"></i>
                </div>`).join('');
        } else if (type === 'macros') {
            const macros = [
                { name: 'Login Flow', action: 'macro_login', icon: 'log-in', desc: 'Full authentication sequence' },
                { name: 'Logout Flow', action: 'macro_logout', icon: 'log-out', desc: 'Session termination sequence' }
            ];
            list.innerHTML = macros.map(t => `
                <div class="tool-mini-card" onclick="Workshop.addToFlow('Macro', '${t.name}', '${t.action}')">
                    <div style="display:flex; align-items:center; gap:10px">
                        <div class="tool-icon-box" style="background:var(--primary-glow); color:var(--primary)"><i data-lucide="${t.icon}"></i></div>
                        <div>
                            <div style="font-size:12px; font-weight:700">${t.name}</div>
                            <div style="font-size:10px; color:var(--text-muted)">${t.desc}</div>
                        </div>
                    </div>
                    <i data-lucide="plus" style="width:14px; color:var(--primary)"></i>
                </div>`).join('');
        } else if (type === 'creds') {
            const creds = await (await Auth.fetch('/credentials')).json();
            const filtered = creds.filter(c => c.group_id == State.materialGroupFilter);
            list.innerHTML = filtered.map(c => `
                <div class="tool-mini-card" onclick="Workshop.addToFlow('Credential', '${c.name}', '${c.username}')">
                    <div style="display:flex; align-items:center; gap:10px">
                        <div class="tool-icon-box" style="background:var(--success-bg); color:var(--success)"><i data-lucide="shield-check"></i></div>
                        <div>
                            <div style="font-size:12px; font-weight:700">${c.name}</div>
                            <div style="font-size:10px; color:var(--text-muted)">User: ${c.username}</div>
                        </div>
                    </div>
                    <i data-lucide="plus" style="width:14px; color:var(--primary)"></i>
                </div>`).join('') || '<div style="text-align:center; color:var(--text-muted); padding:20px">No credentials found for this group</div>';
        }
        lucide.createIcons({ props: { query: '#material-list-scroll' } });
    },
    async addToFlow(type, name, data) { 
        if (data === 'macro_login') {
            const creds = await (await Auth.fetch('/credentials')).json();
            const filtered = creds.filter(c => c.group_id == State.materialGroupFilter);
            
            UI.prompt('Configure Login Flow', [
                { id: 'mode', label: 'Auth Method', type: 'select', options: [
                    { value: 'preset', label: 'Use Preset Credential' },
                    { value: 'manual', label: 'Manual Input' }
                ]},
                { id: 'cred_id', label: 'Select Credential', type: 'select', options: filtered.map(c => ({ value: c.id, label: c.name })) },
                { id: 'user', label: 'Username (Manual)', type: 'text', placeholder: 'admin' },
                { id: 'pass', label: 'Password (Manual)', type: 'password', placeholder: '****' },
                { id: 'has_otp', label: 'Requires OTP?', type: 'select', options: [{value: 'no', label: 'No'}, {value: 'yes', label: 'Yes'}] }
            ], (vals) => {
                const config = { ...vals };
                if (vals.mode === 'preset') {
                    const selected = filtered.find(c => c.id == vals.cred_id);
                    config.display = `Preset: ${selected ? selected.name : 'Unknown'}`;
                } else {
                    config.display = `Manual: ${vals.user}`;
                }
                State.workshopFlow.push({ id: Date.now(), type, name, data, config }); 
                this.renderFlow();
            });
            return;
        }
        State.workshopFlow.push({ id: Date.now(), type, name, data }); 
        this.renderFlow(); 
    },
    removeFromFlow(id) { State.workshopFlow = State.workshopFlow.filter(s => s.id !== id); this.renderFlow(); },
    clearFlow() { State.workshopFlow = []; this.renderFlow(); },
    renderFlow() {
        const canvas = document.getElementById('flow-canvas-body'), count = document.getElementById('step-count');
        count.innerText = `${State.workshopFlow.length} Steps`;
        canvas.innerHTML = State.workshopFlow.map(s => {
            let icon = 'component';
            if (s.type === 'Tool') icon = 'wrench';
            if (s.type === 'Credential') icon = 'key';
            if (s.type === 'Macro') icon = 'zap';
            
            const info = s.config ? `<div style="font-size:10px; color:var(--text-muted)">${s.config.display}</div>` : '';
            
            return `<div class="flow-step">
                <div class="step-type-badge ${s.type.toLowerCase()}">${s.type}</div>
                <div class="step-main">
                    ${s.type === 'UI Component' ? `<img src="${s.data}">` : `<div class="step-icon-box"><i data-lucide="${icon}"></i></div>`}
                    <div class="step-info">
                        <div>${s.name}</div>
                        ${info}
                    </div>
                </div>
                <div class="remove-btn" onclick="Workshop.removeFromFlow(${s.id})"><i data-lucide="trash-2"></i></div>
            </div>`;
        }).join('');
        lucide.createIcons({ props: { query: '#flow-canvas-body' } });
    },
    async generateScript() {
        if (State.workshopFlow.length === 0) { UI.toast('Flow is empty', 'warning'); return; }
        
        const groupName = document.querySelector('#matGroupFilter option:checked').text;
        UI.prompt('Generate Mission', [
            { id: 'name', label: 'Mission Name', type: 'text', placeholder: 'e.g. FGT Dashboard Login' },
            { id: 'url', label: 'Initial URL', type: 'text', placeholder: 'https://...' }
        ], async (vals) => {
            if (!vals.name || !vals.url) return;
            const res = await (await Auth.fetch('/tasks', { 
                method: 'POST', 
                body: JSON.stringify({
                    url: vals.url,
                    goal: vals.name,
                    group_id: parseInt(State.materialGroupFilter),
                    generation_mode: 'precise'
                }) 
            })).json();
            
            if (res.status === 'planning_dispatched') {
                const plan = {
                    test_case_name: vals.name,
                    steps: State.workshopFlow.reduce((acc, s, i) => {
                        if (s.data === 'scroll_find') {
                            const next = State.workshopFlow[i+1];
                            const target = next ? next.name : "target element";
                            acc.push({ 
                                step_number: acc.length + 1, 
                                description: `Scroll down the page until the component '${target}' is found and visible.`, 
                                expected_result: "Element is visible." 
                            });
                        } else if (s.type === 'UI Component') {
                            const prev = State.workshopFlow[i-1];
                            const desc = (prev && prev.data === 'scroll_find') ? `Click the identified component: ${s.name}` : `Locate and click the UI component: ${s.name}`;
                            acc.push({ step_number: acc.length + 1, description: desc, expected_result: "Action performed." });
                        } else if (s.type === 'Tool') {
                            let dText = "";
                            if (s.data === 'fetch_otp') dText = "Perform 2FA: Fetch verification code from email.";
                            else if (s.data === 'wait') dText = "Wait for 5 seconds.";
                            else dText = `Interaction: ${s.name}`;
                            acc.push({ step_number: acc.length + 1, description: dText, expected_result: "Done." });
                        } else if (s.type === 'Macro') {
                            if (s.data === 'macro_login') {
                                const credInfo = s.config.mode === 'preset' ? `preset credentials` : `manual credentials (user: ${s.config.user})`;
                                acc.push({ step_number: acc.length + 1, description: `Navigate to the login page and authenticate using ${credInfo}.`, expected_result: "Login form submitted." });
                                if (s.config.has_otp === 'yes') {
                                    acc.push({ step_number: acc.length + 1, description: "Handle Multi-Factor Authentication: Fetch the OTP code and complete the verification.", expected_result: "MFA successful, dashboard loaded." });
                                }
                            } else if (s.data === 'macro_logout') {
                                acc.push({ step_number: acc.length + 1, description: "Terminate the current session by locating and clicking the 'Logout' or 'Sign Out' button.", expected_result: "User is logged out and redirected to the landing page." });
                            }
                        } else if (s.type === 'Credential') {
                            acc.push({ step_number: acc.length + 1, description: `Authentication: Use credentials for '${s.name}' to login.`, expected_result: "Logged in." });
                        }
                        return acc;
                    }, [])
                };
                
                await Auth.fetch(`/tasks/${res.task_id}/execute`, { 
                    method: 'POST', 
                    body: JSON.stringify(plan) 
                });
                
                UI.toast('Mission Started', 'success');
                State.workshopFlow = [];
                document.querySelector('.side-btn[data-tab="tab-task"]').click();
                MissionLogic.openTask(res.task_id);
            }
        });
    }
};

const CaseArchive = {
    async load() {
        const c = document.getElementById('tab-cases');
        c.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="archive"></i><h2>Case Archive</h2></div>
            </div>
            <div class="card" style="padding:0; overflow:hidden">
                <table>
                    <thead>
                        <tr>
                            <th>Goal</th>
                            <th>Group</th>
                            <th>Creator</th>
                            <th>Scope</th>
                            <th style="width:120px">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="case-table-body">
                        <tr><td colspan="5" style="text-align:center; padding:40px"><div class="spinner" style="margin:0 auto"></div></td></tr>
                    </tbody>
                </table>
            </div>`;
        
        const res = await (await Auth.fetch('/get_scripts')).json();
        State.scripts = res.scripts;
        
        document.getElementById('case-table-body').innerHTML = State.scripts.map(s => `
            <tr>
                <td><strong>${s.goal}</strong><br><small style="color:var(--text-muted)">${s.task_id}</small></td>
                <td><span class="badge badge-blue">${s.group_name || 'N/A'}</span></td>
                <td><div style="display:flex; align-items:center; gap:8px"><i data-lucide="user" style="width:12px"></i> ${s.creator || 'N/A'}</div></td>
                <td><span class="badge ${s.scope==='shared'?'badge-green':'badge-orange'}">${s.scope.toUpperCase()}</span></td>
                <td>
                    <div style="display:flex; gap:8px">
                        <button class="btn btn-blue btn-icon-only" onclick="CaseArchive.runDirectly('${s.task_id}')" title="Run in Background"><i data-lucide="play-circle"></i></button>
                        <button class="btn btn-outline btn-icon-only" onclick="CaseArchive.viewDetails('${s.task_id}')" title="View Case Details"><i data-lucide="eye"></i></button>
                        <button class="btn btn-outline btn-icon-only" onclick="CaseArchive.viewHistory('${s.task_id}')" title="Execution History"><i data-lucide="history"></i></button>
                        <button class="btn btn-red-outline btn-icon-only" onclick="CaseArchive.deleteScript('${s.task_id}')" title="Delete Case"><i data-lucide="trash-2"></i></button>
                    </div>
                </td>
            </tr>`).join('') || '<tr><td colspan="5" style="text-align:center; padding:40px; color:var(--text-muted)">No cases found.</td></tr>';
        
        lucide.createIcons({ props: { query: '#tab-cases' } });
    },
    async deleteScript(id) {
        UI.confirm('Delete this case and its associated Python script?', async () => {
            const res = await Auth.fetch(`/scripts/${id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Case deleted', 'success'); this.load(); }
        });
    },
    async viewDetails(scriptId) {
        try {
            const res = await (await Auth.fetch(`/scripts/${scriptId}`)).json();
            
            const overlay = document.createElement('div');
            overlay.className = 'overlay';
            overlay.innerHTML = `
                <div class="card" style="width:1000px; height:80vh; display:flex; flex-direction:column; background:var(--bg-secondary); border:1px solid var(--border)">
                    <div style="padding:20px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center">
                        <div style="display:flex; align-items:center; gap:12px">
                            <i data-lucide="code" class="text-primary"></i>
                            <h3 style="margin:0">Case Details: ${scriptId}</h3>
                        </div>
                        <button class="btn btn-icon-only" onclick="this.closest('.overlay').remove()"><i data-lucide="x"></i></button>
                    </div>
                    <div style="flex:1; display:flex; overflow:hidden">
                        <div style="width:300px; border-right:1px solid var(--border); padding:20px; overflow-y:auto">
                            <h4 style="margin-top:0; color:var(--text-primary)">Metadata</h4>
                            <div class="meta-item"><strong>Goal:</strong><p>${res.metadata.goal || 'N/A'}</p></div>
                            <div class="meta-item"><strong>URL:</strong><p><a href="${res.metadata.url}" target="_blank" style="color:var(--primary)">${res.metadata.url || 'N/A'}</a></p></div>
                            <div class="meta-item"><strong>Creator:</strong><p>${res.metadata.creator || 'N/A'}</p></div>
                            <div class="meta-item"><strong>Group:</strong><p>${res.metadata.group_name || 'N/A'}</p></div>
                            <div class="meta-item"><strong>Created:</strong><p>${new Date(res.metadata.created_at).toLocaleString()}</p></div>
                        </div>
                        <div style="flex:1; display:flex; flex-direction:column; background:#0d1117">
                            <div style="padding:10px 20px; background:#161b22; border-bottom:1px solid #30363d; display:flex; justify-content:space-between; align-items:center">
                                <span style="font-family:var(--font-mono); font-size:12px; color:#8b949e">Python Implementation</span>
                                <button class="btn btn-outline btn-sm" onclick="navigator.clipboard.writeText(document.getElementById('case-code-block').textContent); UI.toast('Copied to clipboard', 'success')">Copy Code</button>
                            </div>
                            <pre id="case-code-block" style="flex:1; margin:0; padding:20px; overflow:auto; color:#c9d1d9; font-family:var(--font-mono); font-size:13px; line-height:1.5">${res.code}</pre>
                        </div>
                    </div>
                </div>`;
            document.body.appendChild(overlay);
            lucide.createIcons({ props: { query: '.overlay' } });
        } catch (e) { UI.toast('Failed to load details: ' + e.message, 'error'); }
    },
    async runDirectly(tid) {
        const s = State.scripts.find(x => x.task_id === tid);
        if (!s) return;

        UI.toast('Starting background execution...', 'info');
        try {
            const res = await (await Auth.fetch(`/scripts/${tid}/run`, { method: 'POST' })).json();
            if (res.status === 'dispatched') {
                this.openTerminal(tid, res.run_id, s.goal);
            }
        } catch (e) { UI.toast('Failed to start: ' + e.message, 'error'); }
    },
    openTerminal(scriptId, runId, goal) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `
            <div class="card" style="width:800px; height:600px; display:flex; flex-direction:column; background:#0d1117; color:#c9d1d9; border:1px solid #30363d">
                <div style="padding:16px; border-bottom:1px solid #30363d; display:flex; justify-content:space-between; align-items:center">
                    <div style="display:flex; align-items:center; gap:10px">
                        <i data-lucide="terminal" style="color:var(--primary)"></i>
                        <strong style="font-size:14px">Live Execution: ${goal} (Run #${runId})</strong>
                    </div>
                    <button class="btn btn-icon-only" style="background:transparent; border:none; color:#8b949e" onclick="this.closest('.overlay').remove()"><i data-lucide="x"></i></button>
                </div>
                <div id="direct-run-log" style="flex:1; overflow-y:auto; padding:20px; font-family:var(--font-mono); font-size:12px; line-height:1.6; white-space:pre-wrap; background:#010409">
                    Initializing secure connection...
                </div>
                <div style="padding:12px; border-top:1px solid #30363d; text-align:right">
                    <button class="btn btn-outline btn-sm" onclick="this.closest('.overlay').remove()">Close Window</button>
                </div>
            </div>`;
        document.body.appendChild(overlay);
        lucide.createIcons({ props: { query: '.overlay' } });

        const log = document.getElementById('direct-run-log');
        const protocol = location.protocol === 'https:' ? 'wss:' : 'ws:';
        const ws = new WebSocket(`${protocol}//${location.host}/ws/scripts/runs/${runId}/stream`);
        
        ws.onopen = () => log.innerHTML = '--- STREAM CONNECTED ---\n';
        ws.onmessage = (e) => {
            log.innerHTML += e.data;
            log.scrollTop = log.scrollHeight;
        };
        ws.onclose = () => log.innerHTML += `\n--- SESSION FINISHED ---`;
    },
    async viewHistory(scriptId) {
        const res = await (await Auth.fetch(`/scripts/${scriptId}/runs`)).json();
        
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `
            <div class="card" style="width:900px; max-height:80vh; display:flex; flex-direction:column">
                <div style="padding:20px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between">
                    <h3>Execution History: ${scriptId}</h3>
                    <button class="btn btn-icon-only" onclick="this.closest('.overlay').remove()"><i data-lucide="x"></i></button>
                </div>
                <div style="flex:1; overflow-y:auto; padding:20px">
                    <table style="width:100%">
                        <thead><tr><th>Run ID</th><th>Status</th><th>Started</th><th>By</th><th>Logs</th></tr></thead>
                        <tbody>
                            ${res.map(r => `
                                <tr>
                                    <td>#${r.id}</td>
                                    <td><span class="badge ${r.status==='completed'?'badge-green':(r.status==='failed'?'badge-red':'badge-orange')}">${r.status.toUpperCase()}</span></td>
                                    <td>${new Date(r.created_at).toLocaleString()}</td>
                                    <td>${r.user}</td>
                                    <td><button class="btn btn-outline btn-sm" onclick="CaseArchive.showLogs(${r.id})">View Logs</button></td>
                                </tr>`).join('') || '<tr><td colspan="5" style="text-align:center; padding:20px">No history found.</td></tr>'}
                        </tbody>
                    </table>
                </div>
            </div>`;
        document.body.appendChild(overlay);
        lucide.createIcons({ props: { query: '.overlay' } });
    },
    async showLogs(runId) {
        const res = await (await Auth.fetch(`/scripts/runs/${runId}`)).json();
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.innerHTML = `
            <div class="card" style="width:800px; height:600px; display:flex; flex-direction:column; background:#0d1117; color:#c9d1d9">
                <div style="padding:16px; border-bottom:1px solid #30363d; display:flex; justify-content:space-between">
                    <strong>Run #${runId} Logs</strong>
                    <button class="btn btn-icon-only" style="color:white" onclick="this.closest('.overlay').remove()"><i data-lucide="x"></i></button>
                </div>
                <pre style="flex:1; overflow-y:auto; padding:20px; font-size:12px; margin:0; white-space:pre-wrap; background:#010409">${res.logs || 'No logs recorded.'}</pre>
            </div>`;
        document.body.appendChild(overlay);
        lucide.createIcons({ props: { query: '.overlay' } });
    },
    async replay(tid) {
        const s = State.scripts.find(x => x.task_id === tid);
        if (!s) { UI.toast('Case data not found', 'error'); return; }
        
        UI.confirm(`Re-run this archived mission?`, async () => {
            try {
                // 1. Create new task
                const res = await (await Auth.fetch('/tasks', { 
                    method: 'POST', 
                    body: JSON.stringify({
                        url: s.url,
                        goal: s.goal,
                        group_id: s.group_id || 1,
                        generation_mode: 'precise'
                    }) 
                })).json();
                
                if (res.status === 'planning_dispatched') {
                    // 2. Execute with archived plan
                    await Auth.fetch(`/tasks/${res.task_id}/execute`, { 
                        method: 'POST', 
                        body: JSON.stringify(s.plan) 
                    });
                    
                    UI.toast('Re-run started', 'success');
                    document.querySelector('.side-btn[data-tab="tab-task"]').click();
                    MissionLogic.openTask(res.task_id);
                }
            } catch (e) {
                UI.toast('Failed to re-run: ' + e.message, 'error');
            }
        });
    }
};

const CredentialsVault = {
    async load() {
        const c = document.getElementById('tab-credentials');
        if (!c) return;
        c.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="shield-check"></i><h2>Credentials Vault</h2></div>
                <button class="btn btn-blue btn-header" onclick="window.CredentialsVault.addCredential()" style="margin-left:auto">
                    <i data-lucide="plus"></i> Add Credential
                </button>
            </div>
            <div class="card" style="padding:0; overflow:hidden">
                <table>
                    <thead>
                        <tr>
                            <th>Label Name</th>
                            <th>Username</th>
                            <th>OTP Email</th>
                            <th>Group</th>
                            <th style="width:100px">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="credentials-table-body"></tbody>
                </table>
            </div>`;
        await this.render();
        lucide.createIcons({ props: { query: '#tab-credentials' } });
    },
    async render() {
        const tbody = document.getElementById('credentials-table-body');
        if (tbody) tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:20px"><div class="spinner" style="margin:0 auto"></div></td></tr>';
        const creds = await (await Auth.fetch('/credentials')).json();
        
        if (creds.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:40px; color:var(--text-muted)">No group credentials found.</td></tr>';
            return;
        }
        
        tbody.innerHTML = creds.map(c => `
            <tr>
                <td><strong>${c.name}</strong></td>
                <td><code style="background:var(--background); padding:2px 6px; border-radius:4px">${c.username}</code></td>
                <td>${c.email_user ? `<div style="font-size:12px; color:var(--text-secondary)">Email: ${c.email_user}</div>` : '<small style="color:var(--text-muted)">No OTP Email</small>'}</td>
                <td><span class="badge badge-blue">${c.group}</span></td>
                <td>
                    <button class="btn btn-red-outline btn-icon-only" onclick="window.CredentialsVault.deleteCredential(${c.id})">
                        <i data-lucide="trash-2"></i>
                    </button>
                </td>
            </tr>`).join('');
        lucide.createIcons({ props: { query: '#credentials-table-body' } });
    },
    async addCredential() {
        const allGroups = await (await Auth.fetch('/groups/list')).json();
        const myProfile = await (await Auth.fetch('/user/profile')).json();
        const isAdmin = State.role === 'admin';
        const options = isAdmin ? allGroups : myProfile.groups;

        UI.prompt('Add Group Credential', [
            { id: 'name', label: 'Label Name', type: 'text', placeholder: 'e.g. FortiGate Prod' },
            { id: 'u', label: 'Product Username', type: 'text', placeholder: 'admin' },
            { id: 'p', label: 'Product Password', type: 'password', placeholder: 'password' },
            { id: 'email_u', label: 'OTP Email (Optional)', type: 'text', placeholder: 'user@fortinet.com' },
            { id: 'email_p', label: 'OTP Email Password (Optional)', type: 'password', placeholder: 'email password' },
            { id: 'group_id', label: 'Assign to Group', type: 'select', options: options.map(g => ({ value: g.id, label: g.name })) }
        ], async (vals) => {
            if (!vals.name || !vals.u || !vals.p || !vals.group_id) return;
            const res = await Auth.fetch('/credentials', { method: 'POST', body: JSON.stringify({
                name: vals.name, u: vals.u, p: vals.p, email_u: vals.email_u, email_p: vals.email_p, group_id: parseInt(vals.group_id)
            }) });
            if (res.ok) { UI.toast('Credential Saved', 'success'); this.render(); }
        });
    },
    async deleteCredential(id) {
        UI.confirm('Delete this group asset?', async () => {
            const res = await Auth.fetch(`/credentials/${id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Deleted', 'success'); this.render(); }
        });
    }
};
window.CredentialsVault = CredentialsVault;

const ProfileView = {
    async load() {
        const c = document.getElementById('tab-profile');
        if (!c) return;
        c.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="user-cog"></i><h2>Account Settings</h2></div></div><div id="profile-content"></div>`;
        await this.render();
        lucide.createIcons({ props: { query: '#tab-profile' } });
    },
    async render() {
        const container = document.getElementById('profile-content');
        const p = await (await Auth.fetch('/user/profile')).json();
        
        container.innerHTML = `
            <div style="display:grid; grid-template-columns: 1fr 1.5fr; gap:24px">
                <div class="card" style="padding:24px">
                    <h3 style="margin-top:0"><i data-lucide="user" style="vertical-align:middle; margin-right:8px"></i>Profile Info</h3>
                    <div class="form-group"><label>Username</label><div style="font-weight:700; font-size:18px">${p.username}</div></div>
                    <div class="form-group"><label>Role</label><span class="badge ${p.role==='admin'?'badge-green':'badge-blue'}">${p.role}</span></div>
                    <hr style="margin:24px 0; border:0; border-top:1px solid var(--border)">
                    <button class="btn btn-outline" style="width:100%" onclick="window.ProfileView.changePassword()"><i data-lucide="key"></i> Change Password</button>
                </div>
                
                <div class="card" style="padding:24px">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px">
                        <h3 style="margin:0"><i data-lucide="layers" style="vertical-align:middle; margin-right:8px"></i>My Groups</h3>
                        <button class="btn btn-blue btn-header" onclick="window.ProfileView.joinGroup()">
                            <i data-lucide="plus"></i> Join Group
                        </button>
                    </div>
                    <table>
                        <thead>
                            <tr><th>Group Name</th><th style="width:100px">Actions</th></tr>
                        </thead>
                        <tbody>
                            ${p.groups.map(g => `
                                <tr>
                                    <td><strong>${g.name}</strong></td>
                                    <td>
                                        ${g.name !== 'Global' ? `<button class="btn btn-red-outline btn-icon-only" title="Leave" onclick="window.ProfileView.leaveGroup(${g.id}, '${g.name}')"><i data-lucide="log-out"></i></button>` : '<small>Required</small>'}
                                    </td>
                                </tr>`).join('')}
                        </tbody>
                    </table>
                </div>
            </div>`;
        lucide.createIcons({ props: { query: '#profile-content' } });
    },
    async changePassword() {
        const fields = [
            { id: 'old', label: 'Current Password', type: 'password', placeholder: 'Old' },
            { id: 'new', label: 'New Password', type: 'password', placeholder: 'New' },
            { id: 'confirm', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }
        ];
        UI.prompt('Change Password', fields, async (vals) => {
            if (!vals.new || !vals.confirm) return;
            if (vals.new !== vals.confirm) { UI.toast('Passwords do not match', 'error'); return; }
            const res = await Auth.fetch('/user/change-password', { method: 'POST', body: JSON.stringify({ old_p: vals.old, new_p: vals.new }) });
            if (res.ok) UI.toast('Password updated', 'success');
        });
    },
    async joinGroup() {
        const allGroups = await (await Auth.fetch('/groups/list')).json();
        const myProfile = await (await Auth.fetch('/user/profile')).json();
        const myGroupIds = myProfile.groups.map(g => g.id);
        const available = allGroups.filter(g => !myGroupIds.includes(g.id) && g.name.toLowerCase() !== 'global');
        
        const options = available.length > 0 
            ? available.map(g => ({ value: g.id, label: g.name }))
            : [{ value: "", label: "--- ALL GROUPS JOINED ---" }];
        
        UI.prompt('Join New Group', [{ 
            id: 'group_id', 
            label: 'Select Group', 
            type: 'select', 
            options: options 
        }], async (vals) => {
            if (!vals.group_id) {
                UI.toast('No group selected', 'warning');
                return;
            }
            const res = await Auth.fetch(`/admin/groups/${vals.group_id}/users/${myProfile.id}`, { method: 'POST' });
            if (res.ok) { UI.toast('Joined!', 'success'); this.render(); }
        });
    },
    async leaveGroup(gid, name) {
        const myProfile = await (await Auth.fetch('/user/profile')).json();
        UI.confirm(`Leave group "${name}"?`, async () => {
            const res = await Auth.fetch(`/admin/groups/${gid}/users/${myProfile.id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Left group', 'success'); this.render(); }
        });
    }
};
window.ProfileView = ProfileView;

const AdminPanel = {
    async load(subview = 'users') {
        const containerId = subview === 'users' ? 'tab-admin-users' : 'tab-admin-groups', c = document.getElementById(containerId);
        if (!c) return;
        
        c.innerHTML = '<div style="padding:40px; text-align:center"><div class="spinner" style="margin:0 auto"></div></div>';
        const viewTitle = subview === 'users' ? 'User Management' : 'Group Management', viewIcon = subview === 'users' ? 'users' : 'layers';
        
        let headerHtml = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="${viewIcon}"></i><h2 style="margin:0">${viewTitle}</h2></div>`;
        if (subview === 'groups') {
            headerHtml += `<button class="btn btn-blue" style="margin-left:auto" onclick="window.AdminPanel.createGroup()"><i data-lucide="plus"></i> Create Group</button>`;
        }
        headerHtml += `</div><div id="admin-${subview}-content"></div>`;
        
        c.innerHTML = headerHtml;
        
        try {
            if (subview === 'users') await this.renderUsers(); 
            else await this.renderGroups();
        } catch (e) {
            c.innerHTML += `<div style="padding:20px; color:var(--danger)">Failed to load data: ${e.message}</div>`;
        }
        lucide.createIcons({ props: { query: containerId } });
    },
    async renderUsers() {
        const container = document.getElementById('admin-users-content');
        if (!container) return;
        container.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Username</th><th>Role</th><th>Groups</th><th style="width:180px">Actions</th></tr></thead><tbody id="admin-user-table-body"></tbody></table></div>`;
        let users = await (await Auth.fetch('/admin/users')).json();
        document.getElementById('admin-user-table-body').innerHTML = users.map(u => `<tr><td><strong>${u.username}</strong></td><td><span class="badge ${u.role==='admin'?'badge-green':'badge-blue'}">${u.role}</span></td><td><div id="user-groups-${u.id}" style="display:flex; flex-wrap:wrap; gap:4px">${u.groups.map(g => `<span class="badge" style="background:#f1f5f9; color:#475569; padding:2px 8px">${g.name} ${u.username === State.user || State.role==='admin' ? `<span onclick="window.AdminPanel.removeUserFromGroup(${u.id}, ${g.id}, '${u.username}')" style="cursor:pointer; margin-left:4px; font-weight:800">&times;</span>` : ''}</span>`).join('')}</div></td><td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Role" onclick="window.AdminPanel.changeUserRole(${u.id}, '${u.username}', '${u.role}')"><i data-lucide="shield"></i></button><button class="btn btn-outline btn-icon-only" title="Password" onclick="window.AdminPanel.changeUserPassword(${u.id}, '${u.username}')"><i data-lucide="key"></i></button><button class="btn btn-outline btn-icon-only" title="Add Group" onclick="window.AdminPanel.manageUserGroups(${u.id}, '${u.username}')"><i data-lucide="plus-circle"></i></button></div></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-user-table-body' } });
    },
    async changeUserRole(uid, uname, currentRole) {
        if (uname === State.user) { UI.toast("Cannot change your own role", "warning"); return; }
        UI.prompt(`Update Role: ${uname}`, [{ id: 'role', label: 'Select Role', type: 'select', options: [{value:'user', label:'User'}, {value:'admin', label:'Admin'}] }], async (vals) => {
            if (!vals.role || vals.role === currentRole) return;
            const res = await Auth.fetch(`/admin/users/${uid}/role`, { method: 'PUT', body: JSON.stringify(vals.role) });
            if (res.ok) { UI.toast('Role updated', 'success'); this.renderUsers(); }
        });
    },
    async changeUserPassword(uid, uname) {
        const isMe = uname === State.user, fields = isMe ? [{ id: 'old', label: 'Current Password', type: 'password', placeholder: 'Old' }, { id: 'new', label: 'New Password', type: 'password', placeholder: 'New' }, { id: 'confirm', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }] : [{ id: 'new', label: 'New Password', type: 'password', placeholder: 'New' }, { id: 'confirm', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }];
        UI.prompt(`Update Password: ${uname}`, fields, async (vals) => {
            if (!vals.new || !vals.confirm) { UI.toast('All fields required', 'error'); return; }
            if (vals.new !== vals.confirm) { UI.toast('Passwords do not match', 'error'); return; }
            const url = isMe ? '/user/change-password' : `/admin/users/${uid}/reset-password`, body = isMe ? { old_p: vals.old, new_p: vals.new } : { new_p: vals.new };
            const res = await Auth.fetch(url, { method: 'POST', body: JSON.stringify(body) });
            if (res.ok) UI.toast('Password updated', 'success'); else { const d = await res.json(); UI.toast(d.detail || 'Failed', 'error'); }
        });
    },
    async manageUserGroups(uid, uname) {
        const allGroups = await (await Auth.fetch('/groups/list')).json(), availableGroups = allGroups.filter(g => g.name.toLowerCase() !== 'global' && g.name.toLowerCase() !== 'default');
        UI.prompt(`Join Group: ${uname}`, [{ id: 'group_id', label: 'Select Group', type: 'select', options: availableGroups.map(g => ({ value: g.id, label: g.name })) }], async (vals) => {
            if (!vals.group_id) return;
            const res = await Auth.fetch(`/admin/groups/${vals.group_id}/users/${uid}`, { method: 'POST' });
            if (res.ok) { UI.toast('Group added', 'success'); this.renderUsers(); } else UI.toast('Failed', 'error');
        });
    },
    async removeUserFromGroup(uid, gid, uname) {
        UI.confirm(`Remove ${uname} from group?`, async () => {
            const res = await Auth.fetch(`/admin/groups/${gid}/users/${uid}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Group removed', 'success'); this.renderUsers(); } else UI.toast('Failed', 'error');
        });
    },
    async renderGroups() {
        const container = document.getElementById('admin-groups-content');
        if (!container) return;
        container.innerHTML = `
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
        const groups = await (await Auth.fetch('/admin/groups/detail')).json();
        document.getElementById('admin-group-table-body').innerHTML = groups.map(g => `
            <tr>
                <td><strong>${g.name}</strong></td>
                <td><span class="badge badge-blue">${g.users.length} Users</span></td>
                <td>
                    ${g.name !== 'Global' ? `
                        <button class="btn btn-red-outline btn-icon-only" title="Delete Group" onclick="window.window.AdminPanel.deleteGroup(${g.id}, '${g.name}')">
                            <i data-lucide="trash-2"></i>
                        </button>` : ''}
                </td>
            </tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-group-table-body' } });
    },
    async createGroup() {
        UI.prompt('Create New Group', [{ id: 'name', label: 'Group Name', type: 'text', placeholder: 'Enter name...' }], async (vals) => {
            if (!vals.name) { UI.toast('Name is required', 'error'); return; }
            const res = await Auth.fetch('/admin/groups', {
                method: 'POST',
                body: JSON.stringify({ name: vals.name })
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
            const res = await Auth.fetch(`/admin/groups/${gid}`, { 
                method: 'DELETE' 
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
window.AdminPanel = AdminPanel;

const ToolManagement = {
    async load() {
        const c = document.getElementById('tab-admin-tools');
        if (!c) return;
        c.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="wrench"></i><h2>Tool Management</h2></div>
            </div>
            <div id="admin-tools-content">
                <div class="card" style="padding:0; overflow:hidden">
                    <table>
                        <thead>
                            <tr><th>Tool Name</th><th>Description</th><th style="width:120px">Status</th></tr>
                        </thead>
                        <tbody id="admin-tools-table-body">
                            <tr><td colspan="3" style="text-align:center; padding:40px"><div class="spinner" style="margin:0 auto"></div></td></tr>
                        </tbody>
                    </table>
                </div>
            </div>`;
        await this.render();
        lucide.createIcons({ props: { query: '#tab-admin-tools' } });
    },
    async render() {
        const tbody = document.getElementById('admin-tools-table-body');
        try {
            const tools = await (await Auth.fetch('/admin/tools')).json();
            tbody.innerHTML = tools.map(t => `
                <tr>
                    <td><strong>${t.name}</strong></td>
                    <td><span style="font-size:13px; color:var(--text-secondary)">${t.description}</span></td>
                    <td><span class="badge ${t.status==='active'?'badge-green':'badge-orange'}">${t.status.toUpperCase()}</span></td>
                </tr>`).join('');
        } catch (e) {
            tbody.innerHTML = `<tr><td colspan="3" style="text-align:center; padding:20px; color:var(--danger)">Failed to load tools: ${e.message}</td></tr>`;
        }
    }
};

const CommunityCenter = {
    async load() {
        const c = document.getElementById('tab-community');
        c.innerHTML = `
            <div class="table-header-row" id="community-header">
                <div class="header-title-box"><i data-lucide="message-square"></i><h2>Feedback Center</h2></div>
                <button class="btn btn-blue" onclick="CommunityCenter.openSubmitModal()"><i data-lucide="plus"></i> New Request</button>
            </div>
            <div id="issue-content-area" style="max-width:1400px; margin:0 auto">
                <div style="text-align:center; padding:40px"><div class="spinner" style="margin:0 auto"></div></div>
            </div>`;
        lucide.createIcons({ props: { query: '#tab-community' } });
        this.fetchIssues();
    },
    async fetchIssues() {
        try {
            const res = await (await Auth.fetch('/issues')).json();
            State.issues = res;
            this.renderList();
        } catch (e) {
            document.getElementById('issue-content-area').innerHTML = `<div style="color:var(--danger)">Failed to load issues: ${e.message}</div>`;
        }
    },
    renderList() {
        const header = document.getElementById('community-header');
        if (header) {
            header.innerHTML = `
                <div class="header-title-box"><i data-lucide="message-square"></i><h2>Feedback Center</h2></div>
                <button class="btn btn-blue btn-sm" onclick="CommunityCenter.openSubmitModal()" style="margin-left:auto"><i data-lucide="plus"></i> New Request</button>
            `;
            lucide.createIcons({ props: { query: '#community-header' } });
        }

        const container = document.getElementById('issue-content-area');
        if (State.issues.length === 0) {
            container.innerHTML = `
                <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; padding:100px 0; color:var(--text-muted)">
                    <i data-lucide="inbox" style="width:64px; height:64px; margin-bottom:16px; opacity:0.2"></i>
                    <div style="font-size:24px; font-weight:800; letter-spacing:2px; opacity:0.5">NO ISSUE</div>
                    <p style="margin-top:8px; font-size:13px">Everything looks clear. Found something? Click 'New Request'!</p>
                </div>`;
            lucide.createIcons({ props: { query: '#issue-content-area' } });
            return;
        }

        container.innerHTML = State.issues.map(i => `
            <div class="issue-summary-row" onclick="CommunityCenter.viewIssue(${i.id})">
                <div class="issue-badge ${i.status || 'new'}">${(i.status || 'new').toUpperCase()}</div>
                <div class="issue-summary-info">
                    <div class="issue-summary-title">${i.title}</div>
                    <div class="issue-summary-meta">
                        <span><i data-lucide="user" style="width:12px; height:12px"></i> ${i.creator}</span>
                        <span><i data-lucide="calendar" style="width:12px; height:12px"></i> ${new Date(i.created_at).toLocaleDateString()}</span>
                        <span><i data-lucide="message-circle" style="width:12px; height:12px"></i> ${i.replies.length} Replies</span>
                    </div>
                </div>
                <div class="issue-type-label">${(i.type || 'bug').toUpperCase()}</div>
                <div class="priority-badge ${i.priority || 'medium'}">${(i.priority || 'medium').toUpperCase()}</div>
                <i data-lucide="chevron-right" style="color:var(--text-muted)"></i>
            </div>`).join('');
        lucide.createIcons({ props: { query: '#issue-content-area' } });
    },
    viewIssue(id) {
        const i = State.issues.find(x => x.id === id);
        if (!i) return;
        const isAdmin = localStorage.getItem('role') === 'admin';
        const isCreator = i.creator === State.user;
        const container = document.getElementById('issue-content-area');
        
        // Hide global header actions, add back button
        document.getElementById('community-header').innerHTML = `
            <button class="btn btn-outline btn-sm" onclick="CommunityCenter.renderList()"><i data-lucide="arrow-left"></i> Back to List</button>
            <div class="header-title-box" style="margin-left:20px"><i data-lucide="file-text"></i><h2>Request Details</h2></div>
            <div style="margin-left:auto; display:flex; gap:10px">
                ${(isAdmin || isCreator) ? `<button class="btn btn-red-outline btn-sm" onclick="CommunityCenter.deleteIssue(${i.id})"><i data-lucide="trash-2"></i> Delete</button>` : ''}
                ${isAdmin ? `<button class="btn btn-blue btn-sm" onclick="CommunityCenter.openAdminEditModal(${i.id})"><i data-lucide="edit-3"></i> Admin Actions</button>` : ''}
            </div>
        `;

        container.innerHTML = `
            <div class="detail-view-container">
                <div class="detail-header">
                    <div style="display:flex; align-items:center; gap:12px; margin-bottom:16px">
                        <span class="issue-badge ${i.status || 'new'}">${(i.status || 'new').toUpperCase()}</span>
                        <span class="priority-badge ${i.priority || 'medium'}">${(i.priority || 'medium').toUpperCase()}</span>
                        <span class="issue-type-label">${(i.type || 'bug').toUpperCase()}</span>
                    </div>
                    <h1 style="margin:0; font-size:24px; font-weight:800">${i.title}</h1>
                    
                    <div class="detail-meta-grid">
                        <div class="detail-meta-item">
                            <span class="detail-meta-label">Created By</span>
                            <span class="detail-meta-value">${i.creator}</span>
                        </div>
                        <div class="detail-meta-item">
                            <span class="detail-meta-label">Created At</span>
                            <span class="detail-meta-value">${new Date(i.created_at).toLocaleString()}</span>
                        </div>
                        <div class="detail-meta-item">
                            <span class="detail-meta-label">Target Schedule</span>
                            <span class="detail-meta-value">${i.fix_schedule || 'TBD'}</span>
                        </div>
                        ${i.finished_at ? `
                        <div class="detail-meta-item">
                            <span class="detail-meta-label">Finished At</span>
                            <span class="detail-meta-value" style="color:var(--success)">${new Date(i.finished_at).toLocaleString()}</span>
                        </div>` : ''}
                    </div>
                </div>

                <div class="issue-content" style="font-size:16px; background:white; padding:24px; border-radius:12px; border:1px solid var(--border)">
                    ${i.content}
                    
                    ${i.attachments && i.attachments.length > 0 ? `
                    <div class="attachment-list">
                        ${i.attachments.map(a => {
                            const isImg = a.content_type.startsWith('image/');
                            const icon = isImg ? 'image' : 'file-text';
                            return `
                            <div class="attachment-item" style="cursor:pointer" onclick="CommunityCenter.downloadAttachment(${a.id}, '${a.filename}')">
                                <i data-lucide="${icon}"></i>
                                <span>${a.filename}</span>
                            </div>`;
                        }).join('')}
                    </div>
                    ` : ''}
                </div>

                <div style="margin-top:40px">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px">
                        <h3 style="margin:0">Discussion Thread (${i.replies.length})</h3>
                        <button class="btn btn-blue btn-sm" onclick="CommunityCenter.openReplyModal(${i.id})"><i data-lucide="message-circle"></i> Add Reply</button>
                    </div>
                    <div class="reply-thread" style="padding-left:0; border-left:none">
                        ${i.replies.map(r => `
                            <div class="reply-item" style="background:white; border:1px solid var(--border); margin-bottom:12px; padding:16px">
                                <div style="display:flex; justify-content:space-between; margin-bottom:8px">
                                    <span class="reply-user">${r.user}</span>
                                    <span style="font-size:11px; color:var(--text-muted)">${new Date(r.created_at).toLocaleString()}</span>
                                </div>
                                <div class="reply-content" style="color:var(--text-primary)">${r.content}</div>
                            </div>
                        `).join('') || '<p style="text-align:center; color:var(--text-muted); padding:20px">No replies yet.</p>'}
                    </div>
                </div>
            </div>
        `;
        lucide.createIcons({ props: { query: '#tab-community' } });
    },
    openSubmitModal() {
        UI.prompt('Submit Feedback / Request', [
            { id: 'title', label: 'Summary', type: 'text', placeholder: 'Short title...' },
            { id: 'type', label: 'Category', type: 'select', options: [
                { value: 'bug', label: 'Bug Report' },
                { value: 'feature', label: 'Feature Request' },
                { value: 'question', label: 'Question' }
            ]},
            { id: 'priority', label: 'Initial Priority', type: 'select', options: [
                { value: 'low', label: 'Low' },
                { value: 'medium', label: 'Medium' },
                { value: 'high', label: 'High' },
                { value: 'critical', label: 'Critical' }
            ]},
            { id: 'content', label: 'Details', type: 'text', placeholder: 'Explain your requirement or problem...' },
            { id: 'files', label: 'Reference Files (Optional)', type: 'file' }
        ], async (vals) => {
            if (!vals.title || !vals.content) return;
            
            const fd = new FormData();
            fd.append('title', vals.title);
            fd.append('content', vals.content);
            fd.append('issue_type', vals.type);
            fd.append('priority', vals.priority);
            
            if (vals.files && vals.files.length > 0) {
                for (let i = 0; i < vals.files.length; i++) {
                    fd.append('files', vals.files[i]);
                }
            }

            const res = await Auth.fetch('/issues', {
                method: 'POST',
                body: fd
            });
            if (res.ok) { UI.toast('Submitted!', 'success'); this.fetchIssues(); }
        });
    },
    openAdminEditModal(issueId) {
        const i = State.issues.find(x => x.id === issueId);
        UI.prompt('Admin: Update Metadata', [
            { id: 'status', label: 'Status', type: 'select', options: [
                { value: 'new', label: 'New' },
                { value: 'assigned', label: 'Assigned' },
                { value: 'denied', label: 'Denied' },
                { value: 'completed', label: 'Completed' }
            ]},
            { id: 'priority', label: 'Priority', type: 'select', options: [
                { value: 'low', label: 'Low' },
                { value: 'medium', label: 'Medium' },
                { value: 'high', label: 'High' },
                { value: 'critical', label: 'Critical' }
            ]},
            { id: 'schedule', label: 'Fix Schedule', type: 'text', placeholder: 'e.g. v1.1 or 2026-Q2' }
        ], async (vals) => {
            const res = await Auth.fetch(`/issues/${issueId}/admin_update`, {
                method: 'PUT',
                body: JSON.stringify(vals)
            });
            if (res.ok) { 
                UI.toast('Metadata updated', 'success'); 
                const updated = await (await Auth.fetch('/issues')).json();
                State.issues = updated;
                this.viewIssue(issueId); 
            }
        });
        // Pre-fill
        setTimeout(() => {
            document.getElementById('status').value = i.status;
            document.getElementById('priority').value = i.priority;
            document.getElementById('schedule').value = i.fix_schedule || '';
        }, 50);
    },
    openReplyModal(issueId) {
        UI.prompt('Reply to Issue', [
            { id: 'content', label: 'Your Message', type: 'text', placeholder: 'Write something...' }
        ], async (vals) => {
            if (!vals.content) return;
            const res = await Auth.fetch(`/issues/${issueId}/reply`, {
                method: 'POST',
                body: JSON.stringify({ content: vals.content })
            });
            if (res.ok) { 
                UI.toast('Reply posted', 'success'); 
                const updated = await (await Auth.fetch('/issues')).json();
                State.issues = updated;
                this.viewIssue(issueId); 
            }
        });
    },
    async updateStatus(issueId, status) {
        const res = await Auth.fetch(`/issues/${issueId}/admin_update`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
        if (res.ok) { UI.toast(`Status updated to ${status}`, 'success'); this.fetchIssues(); }
    },
    async deleteIssue(id) {
        UI.confirm('Delete this feedback ticket permanently?', async () => {
            const res = await Auth.fetch(`/issues/${id}`, { method: 'DELETE' });
            if (res.ok) { 
                UI.toast('Ticket deleted', 'success'); 
                this.renderList();
                this.fetchIssues(); 
            }
        });
    },
    async downloadAttachment(id, filename) {
        try {
            const res = await fetch(`/attachments/${id}`, {
                headers: { 'Authorization': `Bearer ${State.token}` }
            });
            if (!res.ok) { UI.toast('Failed to download file', 'error'); return; }
            
            const blob = await res.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            a.remove();
        } catch (e) {
            UI.toast('Download error: ' + e.message, 'error');
        }
    }
};

window.CommunityCenter = CommunityCenter;
window.ToolManagement = ToolManagement;

