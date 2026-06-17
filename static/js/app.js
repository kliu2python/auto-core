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
    taskId: '', plan: null, taskStatus: null, taskUrl: '', taskGoal: '', taskVideoUrl: '', history: [], finalResults: [], ws: null,
    stage: 0,
    user: localStorage.getItem('username') || null,
    role: localStorage.getItem('role'),
    token: localStorage.getItem('token'),
    shareMode: false,
    shareToken: null,
    sharePoller: null,
    tasks: [], searchQuery: '', statusFilter: 'all', currentPage: 1, pageSize: 8,
    adminUsersPage: 1, adminGroupsPage: 1, adminToolsPage: 1, adminMobileAppsPage: 1,
    adminLogsPage: 1, adminLogsPageSize: 100,
    dashboardTimer: null,
    allKnowledge: [],
    kbQuery: '',
    // Lego & 2.0 State
    registry: [], // List of available blocks
    batchTargets: [],
    batchDrafts: [],
    batchSavedCases: [],
    batchSelectedDraftIds: new Set(),
    batchSelectedCaseIds: new Set(),
    batchGenerationSession: null,
    batchGenerationStatus: null,
    batchAnalyzingToastCount: 0,
    batchPoller: null,
    batchRunMobileConfig: null,
    batchRunDevices: [],
    batchRunApps: [],
    browserTab: 'test', // 'test', 'tool', 'cred'
    credentials: [],
    activeSkills: [], // Non-linear tools (UIUX, OTP, etc)
    composedSteps: [], // Current blocks in generator
    testCases: [], // Saved composed cases
    aiChatHistory: [], // Session history for AI Test Builder
    // Execution Review State
    viewerIndex: -1,
    issues: [],
    scripts: [],
    // Change tracking for unsaved edits
    hasUnsavedChanges: false,
    currentStageHasChanges: false,
    replanTimer: null,
    replanCountdown: 300 // 5 minutes in seconds
};

const UI = {
    escapeHTML(value) {
        return String(value ?? '').replace(/[&<>"']/g, ch => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;'
        }[ch]));
    },
    toast(message, type = 'info', key = null) {
        if (key && localStorage.getItem(`toast_hidden_${key}`)) return;
        const container = document.getElementById('toast-container');
        if (!container) return;
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        let content = `<span>${message}</span>`;
        if (key) {
            content += `<div style="margin-left:auto; padding-left:12px; border-left:1px solid #eee; font-size:11px; opacity:0.6; cursor:pointer; white-space:nowrap" onclick="localStorage.setItem('toast_hidden_${key}', 'true'); this.parentElement.remove()">Never show</div>`;
        }
        
        toast.innerHTML = content;
        container.appendChild(toast);
        setTimeout(() => { if(toast.parentElement) { toast.style.opacity = '0'; setTimeout(() => toast.remove(), 500); } }, 4000);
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

        // Helper to render password toggle eye icon
        const renderInput = (f) => {
            const valueAttr = f.value !== undefined && f.value !== null ? `value="${String(f.value).replace(/"/g, '\\\'')}"` : '';
            const hasValue = f.value && String(f.value).length > 0;
            const showToggle = f.togglePassword && f.type === 'password' && hasValue;

            if (f.type === 'select') {
                const selectedVal = f.value !== undefined ? f.value : f.options[0]?.value;
                return `<select id="prompt-${f.id}" style="width:100%">${f.options.map(o => `<option value="${o.value}" ${o.value == selectedVal ? 'selected' : ''}>${o.label}</option>`).join('')}</select>`;
            } else if (f.type === 'checkbox') {
                return `<div style="display:flex; align-items:center; gap:8px">
                         <input type="checkbox" id="prompt-${f.id}" ${f.checked ? 'checked' : ''} style="width:auto">
                         <span style="font-size:13px; color:var(--text-main)">${f.description || ''}</span>
                       </div>`;
            } else if (f.type === 'file') {
                return `<input type="file" id="prompt-${f.id}" style="width:100%" multiple>`;
            } else {
                return `<div style="position:relative">
                    <input type="${f.type}" id="prompt-${f.id}" placeholder="${f.placeholder}" ${valueAttr} style="width:100%; padding-right: ${showToggle ? '36px' : '12px'}">
                    ${showToggle ? `<button type="button" onclick="window.togglePasswordVisibility('prompt-${f.id}', this)" style="position:absolute; right:8px; top:50%; transform:translateY(-50%); background:none; border:none; cursor:pointer; padding:4px; display:flex; align-items:center; justify-content:center; color:var(--text-secondary)">
                        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
                    </button>` : ''}
                </div>`;
            }
        };

        overlay.innerHTML = `<div class="card" style="width:400px">
            <h3 style="margin-top:0">${title}</h3>
            <div id="prompt-fields-container">
                ${fields.map(f => `<div style="margin-bottom:16px; text-align:left">
                    <label style="font-size:12px; font-weight:700; color:var(--text-secondary); display:block; margin-bottom:4px">${f.label}</label>
                    ${renderInput(f)}
                </div>`).join('')}
            </div>
            <div style="display:flex; justify-content:flex-end; gap:8px; margin-top:24px">
                <button class="btn btn-outline" id="prompt-cancel">Cancel</button>
                <button class="btn btn-blue" id="prompt-confirm">Submit</button>
            </div>
        </div>`;
        document.body.appendChild(overlay);
        overlay.querySelector('#prompt-cancel').onclick = () => overlay.remove();
        overlay.querySelector('#prompt-confirm').onclick = async () => {
            const values = {};
            let hasError = false;
            fields.forEach(f => {
                const el = document.getElementById(`prompt-${f.id}`);
                if (!el) { console.error(`Field element prompt-${f.id} not found`); hasError = true; return; }
                if (f.type === 'file') values[f.id] = el.files;
                else if (f.type === 'checkbox') values[f.id] = el.checked;
                else values[f.id] = el.value;
            });
            if (hasError) { UI.toast('Internal Error: Form corrupted', 'error'); return; }
            
            try {
                const confirmBtn = overlay.querySelector('#prompt-confirm');
                confirmBtn.disabled = true;
                confirmBtn.innerText = 'Processing...';
                await onConfirm(values);
                overlay.remove();
            } catch (e) {
                console.error('Prompt confirmation failed:', e);
                UI.toast(e.message || 'Action failed', 'error');
                const confirmBtn = overlay.querySelector('#prompt-confirm');
                confirmBtn.disabled = false;
                confirmBtn.innerText = 'Submit';
            }
        };
    },
    renderPagination(targetId, page, totalPages, onPageChange, pageSize, onPageSizeChange, total) {
        const container = document.getElementById(targetId);
        if (!container) return;
        if (totalPages <= 1 && !onPageSizeChange) { container.innerHTML = ''; return; }
        
        const start = (page - 1) * pageSize + 1;
        const end = Math.min(page * pageSize, total);

        let statsHtml = '';
        if (total !== undefined) {
            statsHtml = `<span class="page-info" style="font-size:12px; color:var(--text-secondary)">Showing <strong>${start}-${end}</strong> of <strong>${total}</strong></span>`;
        }

        let pageSizeHtml = '';
        if (onPageSizeChange && pageSize) {
            pageSizeHtml = `
                <div style="display:flex; align-items:center; gap:8px;">
                    <span style="font-size:12px; color:var(--text-muted)">Show:</span>
                    <select id="${targetId}-size" class="btn btn-outline btn-xs" style="padding:2px 4px; height:24px; font-size:11px">
                        <option value="5" ${pageSize == 5 ? 'selected' : ''}>5</option>
                        <option value="8" ${pageSize == 8 ? 'selected' : ''}>8</option>
                        <option value="10" ${pageSize == 10 ? 'selected' : ''}>10</option>
                    </select>
                </div>
            `;
        }

        container.innerHTML = `
            <div class="pagination-controls" style="display:flex; align-items:center; width:100%; padding: 10px;">
                <div style="display:flex; align-items:center; gap:24px; flex:1">
                    ${statsHtml}
                    ${pageSizeHtml}
                </div>
                <div style="display:flex; gap:8px; align-items:center">
                    <button class="btn btn-outline btn-sm" id="${targetId}-prev" ${page <= 1 ? 'disabled' : ''}>
                        <i data-lucide="chevron-left" style="width:14px; height:14px"></i>
                    </button>
                    <span style="font-size:12px; font-weight:700; min-width:40px; text-align:center">${page} / ${totalPages}</span>
                    <button class="btn btn-outline btn-sm" id="${targetId}-next" ${page >= totalPages ? 'disabled' : ''}>
                        <i data-lucide="chevron-right" style="width:14px; height:14px"></i>
                    </button>
                </div>
            </div>`;
        
        container.querySelector(`#${targetId}-prev`).onclick = () => onPageChange(page - 1);
        container.querySelector(`#${targetId}-next`).onclick = () => onPageChange(page + 1);
        
        if (onPageSizeChange) {
            const sizeSel = container.querySelector(`#${targetId}-size`);
            if (sizeSel) {
                sizeSel.onchange = (e) => onPageSizeChange(parseInt(e.target.value));
            }
        }

        lucide.createIcons({ props: { query: `#${targetId}` } });
    },
    modal(content) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.id = 'active-modal-overlay';
        overlay.innerHTML = `<div class="card" style="position:relative">${content}</div>`;
        document.body.appendChild(overlay);
        // Optional: click outside to close
        overlay.onclick = (e) => { if (e.target === overlay) UI.closeModal(); };
    },
    closeModal() {
        const modal = document.getElementById('active-modal-overlay');
        if (modal) modal.remove();
    },
    // Toggle password visibility
    togglePasswordVisibility(inputId, btn) {
        const input = document.getElementById(inputId);
        if (!input) return;
        const isHidden = input.type === 'password';
        input.type = isHidden ? 'text' : 'password';
        // Update icon
        btn.innerHTML = isHidden
            ? '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/><line x1="2" y1="2" x2="22" y2="22"/></svg>'
            : '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>';
    },
    async copyToClipboard(text, opts = {}) {
        const value = String(text ?? '');
        try {
            if (navigator.clipboard && window.isSecureContext) {
                await navigator.clipboard.writeText(value);
                if (!opts.silent) this.toast('Copied to clipboard!', 'success');
                return true;
            }

            const textarea = document.createElement('textarea');
            textarea.value = value;
            textarea.setAttribute('readonly', '');
            textarea.style.position = 'fixed';
            textarea.style.left = '-9999px';
            textarea.style.top = '0';
            document.body.appendChild(textarea);
            textarea.focus();
            textarea.select();
            const ok = document.execCommand && document.execCommand('copy');
            textarea.remove();
            if (ok) {
                if (!opts.silent) this.toast('Copied to clipboard!', 'success');
                return true;
            }
            throw new Error('Clipboard API is unavailable in this browser context');
        } catch (err) {
            console.error('Copy failed:', err);
            if (!opts.silent) this.toast('Copy unavailable. Select the text manually.', 'warning');
            return false;
        }
    },
    showShareLink(url) {
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.id = 'active-modal-overlay';
        overlay.innerHTML = `
            <div class="card" style="width:min(560px, calc(100vw - 32px)); position:relative">
                <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; margin-bottom:14px">
                    <h3 style="margin:0">Public Mission Link</h3>
                    <button class="btn btn-outline btn-icon-only" id="share-link-close" title="Close"><i data-lucide="x"></i></button>
                </div>
                <div style="display:flex; gap:8px; align-items:stretch">
                    <input id="share-link-field" readonly value="${this.escapeHTML(url)}" style="flex:1; min-width:0; font-family:monospace">
                    <button class="btn btn-blue" id="share-link-copy"><i data-lucide="copy"></i> Copy</button>
                </div>
                <div style="font-size:12px; color:var(--text-muted); margin-top:10px">
                    If quick copy is blocked by the browser, select the link field and copy it manually.
                </div>
            </div>`;
        document.body.appendChild(overlay);
        const input = overlay.querySelector('#share-link-field');
        const copyBtn = overlay.querySelector('#share-link-copy');
        overlay.querySelector('#share-link-close').onclick = () => overlay.remove();
        overlay.onclick = (e) => { if (e.target === overlay) overlay.remove(); };
        input.onclick = () => input.select();
        input.focus();
        input.select();
        copyBtn.onclick = async () => {
            const copied = await UI.copyToClipboard(url, { silent: true });
            if (copied) UI.toast('Public mission link copied', 'success');
            else {
                input.focus();
                input.select();
                UI.toast('Copy unavailable. Link selected for manual copy.', 'warning');
            }
        };
        lucide.createIcons({ props: { query: '.overlay' } });
    },
    showImageDirect(url) {        const overlay = document.createElement('div');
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
    },
    toggleNavGroup(el) {
        const group = el.parentElement;
        const wasExpanded = group.classList.contains('expanded');
        
        // 1. Close all other groups
        document.querySelectorAll('.nav-group').forEach(g => {
            if (g !== group) g.classList.remove('expanded');
        });

        // 2. Toggle current group
        if (!wasExpanded) {
            group.classList.add('expanded');
            // 3. Auto-activate first child if it exists
            const firstChild = group.querySelector('.side-btn');
            if (firstChild) firstChild.click();
        } else {
            group.classList.remove('expanded');
        }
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
            if (State.stage === 1 && !State.taskId) {
                setTimeout(() => Onboarding.startTabTour('tab-mission-config'), 500);
            }
        }
        if (typeof MissionLogic !== 'undefined') {
            MissionLogic.updateTargetEnvironmentDisplay();
        }
    },
    renderDashboardBase() {
        const h = document.getElementById('mission-header'), b = document.getElementById('mission-body'), f = document.getElementById('mission-footer');
        if (!h || !b || !f || h.innerHTML !== "") return;
        h.innerHTML = `<div class="table-header-row"><div class="header-title-box"><i data-lucide="list"></i><h2>Mission Control</h2></div><div class="search-wrapper"><input type="text" id="taskSearch" placeholder="Search mission..." value="${State.searchQuery}"></div><div class="filter-controls"><select id="statusFilter"><option value="all">All</option><option value="planning">Planning</option><option value="ready">Ready</option><option value="running">Running</option><option value="recovering">Recovering</option><option value="completed">Completed</option><option value="achieved">Succeed</option><option value="failed">Failed</option><option value="stopped">Stopped</option></select></div><button class="btn btn-blue btn-header" onclick="State.stage=1; State.taskId=''; MissionView.render()"><i data-lucide="plus"></i> New</button></div>`;
        b.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Mission</th><th style="width:100px">Group</th><th style="width:100px">Creator</th><th style="width:100px">Started</th><th style="width:100px">Finished</th><th style="width:120px">Status</th><th style="width:220px">Actions</th></tr></thead><tbody id="task-table-body"><tr><td colspan="7" style="text-align:center; padding:40px; color:var(--text-muted)">Loading missions...</td></tr></tbody></table></div>`;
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
                    ${nodes.map(n => {
                        const isActive = State.stage === n.id;
                        const isDone = State.stage > n.id;
                        const isDisabled = isActive; // Disable button when on current stage
                        return `
                        <div class="nav-node ${isActive ? 'active' : ''} ${isDone ? 'done' : ''}"
                             onclick="${isDisabled ? '' : 'MissionLogic.setStage(' + n.id + ')'}"
                             style="${isDisabled ? 'cursor:not-allowed; opacity:0.5;' : 'cursor:pointer'}">
                            <div class="node-circle">${n.id}</div>
                            <div class="system-status">${n.label}</div>
                        </div>`;
                    }).join('')}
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

        const getStatusColor = (status) => {
            const colors = {
                'completed': '#059669',    // green
                'achieved': '#059669',     // green
                'ready': '#0891b1',        // teal
                'failed': '#dc2626',       // red
                'pending': '#475569',      // gray
                'planning': '#2563eb',     // blue
                'running': '#0284c7',      // light blue
                'recovering': '#d97706',   // amber
                'stopped': '#64748b'       // slate
            };
            return colors[status] || '#475569';
        };

        body.innerHTML = pageData.map(t => `<tr>
            <td title="${t.goal}"><div class="table-truncate" style="font-weight:600">${t.goal}</div></td>
            <td><span class="badge" style="background:#f1f5f9; color:#475569">${t.group}</span></td>
            <td>${t.creator}</td>
            <td style="font-size:13px">${fmtPST(t.started_at)}</td>
            <td style="font-size:13px">${fmtPST(t.finished_at)}</td>
            <td>
                <span class="badge" style="background:${getStatusColor(t.status)}20; color:${getStatusColor(t.status)}; font-weight:600; font-size:13px; text-transform:capitalize">${t.status === 'achieved' ? 'Succeed' : (t.status === 'failed' ? 'Failed' : (t.status === 'stopped' ? 'Stopped' : t.status))}</span>
            </td>
            <td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Open" onclick="MissionLogic.openTask('${t.id}')"><i data-lucide="external-link"></i></button>${(t.is_mine || State.role === 'admin') ? `<button class="btn btn-outline btn-icon-only" style="${t.is_public ? 'color:var(--primary); border-color:var(--primary); background:rgba(0,112,243,0.1)' : ''}" title="${t.is_public ? 'Unshare' : 'Share with Group'}" onclick="MissionLogic.shareTask('${t.id}', ${!t.is_public})"><i data-lucide="${t.is_public ? 'users-2' : 'share-2'}"></i></button><button class="btn btn-outline btn-icon-only" title="Copy Public Link" onclick="MissionLogic.createShareLink('${t.id}')"><i data-lucide="link"></i></button>` : ''}${['running','recovering'].includes(t.status) && (t.is_mine || State.role === 'admin') ? `<button class="btn btn-red-outline btn-icon-only" title="Stop Mission" onclick="MissionLogic.stopTask('${t.id}')"><i data-lucide="square"></i></button>` : ''}${['ready','failed','planning','stopped'].includes(t.status) ? `<button class="btn btn-outline btn-icon-only" title="Regenerate" onclick="MissionLogic.replanTask('${t.id}')"><i data-lucide="rotate-cw"></i></button>` : ''}<button class="btn btn-red-outline btn-icon-only" title="Delete" onclick="MissionLogic.deleteTask('${t.id}')"><i data-lucide="trash-2"></i></button></div></td>
        </tr>`).join('');
        
        UI.renderPagination('task-pagination', State.currentPage, totalPages, (p) => {
            State.currentPage = p;
            this.renderTable();
        }, State.pageSize, (s) => {
            State.pageSize = s;
            State.currentPage = 1;
            this.renderTable();
        }, total);
        lucide.createIcons({ props: { query: '#task-table-body' } });
    },
    renderCurrentStage() {
        const reg = document.getElementById('stage-region');
        if (!reg) return;
        switch(State.stage) {
            case 1: 
                const isReview = !!State.taskId;
                const loadCreds = (gid, autoSelectName) => {
                    Auth.fetch('/credentials').then(r=>r.json()).then(creds => {
                        const sel = document.getElementById('credSelect');
                        if(!sel) return;
                        const filtered = creds.filter(c => c.group_id == gid);
                        sel.innerHTML = '<option value="">-- Manual Input --</option>' + filtered.map(c => {
                            const label = c.username || c.email_user || 'OTP only';
                            return `<option value="${c.id}" data-u="${c.username || ''}" data-p="${c.password || ''}" data-eu="${c.email_user || ''}" data-ep="${c.email_pass || ''}" data-pop3="${c.pop3_server || 'pop.gmail.com'}">${c.name} (${label})</option>`;
                        }).join('');
                        
                        if (autoSelectName) {
                            const target = Array.from(sel.options).find(o => o.text.includes(autoSelectName));
                            if (target) {
                                sel.value = target.value;
                                MissionLogic.applyCredential(sel);
                            } else if (sel.options.length > 1) {
                                sel.selectedIndex = 1;
                                MissionLogic.applyCredential(sel);
                            }
                        }
                    });
                };
                
                const loadConfigMaps = (gid) => {
                    Auth.fetch('/config-maps').then(r=>r.json()).then(maps => {
                        const sel = document.getElementById('configMapSelect');
                        if(!sel) return;
                        const filtered = maps.filter(m => m.group_id == gid);
                        sel.innerHTML = '<option value="">-- No Config Map --</option>' + filtered.map(m => `<option value="${m.id}">${m.name} (${m.filename})</option>`).join('');
                    });
                };
                
                if (!isReview) {
                    Promise.all([Auth.fetch('/groups/list'), Auth.fetch('/user/profile')]).then(async ([gr, pr]) => {
                        const allGroups = await gr.json();
                        const profile = await pr.json();
                        const gs = document.getElementById('groupSelect');
                        const ui = document.getElementById('urlInput');
                        if(gs) {
                            const options = State.role === 'admin' ? allGroups : profile.groups;
                            gs.innerHTML = options.map(g=>`<option value="${g.id}">${g.name}</option>`).join('');
                            
                            const handleGroupChange = (val, text) => {
                                if (text === 'FIC') {
                                    if (ui) ui.value = 'https://fic.fortinet.com';
                                    loadCreds(val, 'fic_test_acc');
                                } else {
                                    loadCreds(val);
                                }
                                loadConfigMaps(val);
                            };

                            handleGroupChange(gs.value, gs.options[gs.selectedIndex].text);
                            gs.onchange = (e) => handleGroupChange(e.target.value, e.target.options[e.target.selectedIndex].text);
                        }
                    });
                }

                // Analyze failure reason and extract summary
                const analyzeFailure = (reason) => {
                    if (!reason) return { summary: 'Unknown error', errorType: 'error' };
                    const lower = reason.toLowerCase();
                    if (lower.includes('terminal_business_error')) return { summary: 'Automation could not finish', errorType: 'blocked' };
                    if (lower.includes('404') && lower.includes('docker')) return { summary: 'Docker image not found', errorType: 'docker' };
                    if (lower.includes('404')) return { summary: 'Resource not found', errorType: 'not-found' };
                    if (lower.includes('timeout')) return { summary: 'Connection timeout', errorType: 'timeout' };
                    if (lower.includes('connection')) return { summary: 'Connection error', errorType: 'connection' };
                    if (lower.includes('permission') || lower.includes('authorized')) return { summary: 'Permission denied', errorType: 'auth' };
                    if (lower.includes('out of memory') || lower.includes('oom')) return { summary: 'Out of memory', errorType: 'memory' };
                    return { summary: 'Execution failed', errorType: 'error' };
                };

                reg.innerHTML = `
                <div class="card form-card">
                    <h3>${isReview ? 'Mission Configuration' : 'Initialize Mission'}</h3>
                    ${isReview && State.failureReason ? `
                    <div style="background:rgba(239, 68, 68, 0.1); border:1px solid var(--danger); border-radius:8px; margin-bottom:20px; overflow:hidden">
                        <div style="display:flex; align-items:center; justify-content:space-between; padding:12px 16px; cursor:pointer; user-select-none" onclick="toggleFailureDetails()">
                            <div style="display:flex; align-items:center; gap:8px; color:var(--danger); font-weight:600">
                                <i data-lucide="circle-alert" style="width:18px; height:18px"></i>
                                <span>Failed: ${analyzeFailure(State.failureReason).summary}</span>
                            </div>
                            <span id="failure-toggle" style="font-size:12px; color:var(--danger); font-weight:500">Show more</span>
                        </div>
                        <div id="failure-details" style="display:none; padding:0 16px 16px; font-size:13px; color:var(--text-secondary); border-top:1px solid rgba(239, 68, 68, 0.3); margin-top:8px; padding-top:12px; white-space:pre-wrap; word-break:break-word; max-height:300px; overflow-y:auto">${State.failureReason || ''}</div>
                    </div>` : ''}
                    ${isReview ? `
                    <div class="form-group-row">
                        <label>Target Group</label>
                        <select id="groupSelect" onchange="MissionLogic.trackConfigChanges()"></select>
                    </div>
                    <div class="form-group-row">
                        <label>Group Credentials</label>
                        <select id="credSelect" onchange="MissionLogic.trackConfigChanges()"></select>
                    </div>
                    <div class="form-group-row">
                        <label>Config Map (Env Vars)</label>
                        <select id="configMapSelect" onchange="MissionLogic.trackConfigChanges()"></select>
                    </div>` : `
                    <div class="form-group-row">
                        <label>Target Group</label>
                        <select id="groupSelect"></select>
                    </div>
                    <div class="form-group-row">
                        <label>Group Credentials</label>
                        <select id="credSelect" onchange="MissionLogic.applyCredential(this)"></select>
                    </div>
                    <div class="form-group-row">
                        <label>Config Map (Env Vars)</label>
                        <select id="configMapSelect"></select>
                    </div>
                    <div class="form-group-row">
                        <label>Platform</label>
                        <div class="platform-toggle">
                            <label class="toggle-option">
                                <input type="radio" name="platformType" value="web" checked onchange="MissionLogic.onPlatformTypeChange()">
                                <span>Web (Desktop)</span>
                            </label>
                            <label class="toggle-option">
                                <input type="radio" name="platformType" value="mobile" onchange="MissionLogic.onPlatformTypeChange()">
                                <span>Mobile (Device/Cloud)</span>
                            </label>
                        </div>
                    </div>`}
                    <div class="form-group-row">
                        <label>Target URL / Deep Link</label>
                        <div id="target-env-wrapper" style="width:100%">
                            <input type="text" id="urlInput" value="${isReview ? State.taskUrl : 'http://10.160.13.190'}" ${isReview ? 'disabled' : ''} oninput="MissionLogic.trackConfigChanges()">
                            <button type="button" id="mobile-config-summary" onclick="MissionLogic.editMobileConfig()" style="display:none; width:100%; text-align:left; border:1px solid var(--border); background:var(--bg-main); border-radius:var(--radius-sm); padding:12px; cursor:pointer; color:var(--text-main)">
                            </button>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Mission (max 60 chars)</label>
                        <input type="text" id="missionInput" placeholder="Enter mission subject..." value="${isReview ? State.taskMission : ''}" maxlength="60" style="width:100%; font-size:14px; padding:10px 12px; box-sizing:border-box" oninput="MissionLogic.trackConfigChanges()">
                    </div>
                    <div class="form-group">
                        <label>Goal</label>
                        <textarea id="goalInput" placeholder="Describe..." style="width:100%; height:120px" oninput="MissionLogic.trackConfigChanges()">${isReview ? State.taskGoal : ''}</textarea>
                    </div>
                    ${isReview ? `
                    <div style="margin-top:24px; display:flex; flex-direction:column; gap:12px; padding:12px; background:var(--background); border-radius:var(--radius-md)">
                        <div style="display:flex; align-items:center; gap:10px">
                            <input type="checkbox" id="uiuxToggle" ${State.originalTask?.enable_uiux ? 'checked' : ''} style="width:18px; height:18px; margin:0; cursor:pointer" onchange="MissionLogic.trackConfigChanges()">
                            <label for="uiuxToggle" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Enable AI UI/UX Verification (Skill)</label>
                        </div>
                        <div style="display:flex; align-items:center; gap:10px">
                            <input type="checkbox" id="publicToggle" ${State.originalTask?.is_public ? 'checked' : ''} style="width:18px; height:18px; margin:0; cursor:pointer" onchange="MissionLogic.trackConfigChanges()">
                            <label for="publicToggle" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Make Public</label>
                        </div>
                    </div>
                    <button id="config-restart-button" style="width:100%; margin-top:32px; height:48px; justify-content:center" class="btn btn-blue" onclick="MissionLogic.restartOrchestration()"><i data-lucide="refresh-cw"></i> Re-Start Orchestration</button>
                </div>` : `
                    <div class="form-group">
                        <label>Generation Mode</label>
                        <div style="display:flex; gap:16px; margin-top:8px">
                            <label style="display:flex; align-items:center; gap:8px; cursor:pointer; text-transform:none"><input type="radio" name="genMode" value="fuzzy" checked style="width:auto; margin:0"> <span>Fuzzy (Faster)</span></label>
                            <label style="display:flex; align-items:center; gap:8px; cursor:pointer; text-transform:none"><input type="radio" name="genMode" value="precise" style="width:auto; margin:0"> <span>Precise (Search KB)</span></label>
                        </div>
                    </div>
                    <div style="margin-top:24px; display:flex; flex-direction:column; gap:12px; padding:12px; background:var(--background); border-radius:var(--radius-md)">
                        <div style="display:flex; align-items:center; gap:10px">
                            <input type="checkbox" id="uiuxToggle" checked style="width:18px; height:18px; margin:0; cursor:pointer">
                            <label for="uiuxToggle" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Enable AI UI/UX Verification (Skill)</label>
                        </div>
                        <div style="display:flex; align-items:center; gap:10px">
                            <input type="checkbox" id="publicToggle" style="width:18px; height:18px; margin:0; cursor:pointer">
                            <label for="publicToggle" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Make Public</label>
                        </div>
                    </div>
                    <button class="btn btn-blue" style="width:100%; margin-top:32px; height:48px; justify-content:center" onclick="MissionLogic.createNewTask()"><i data-lucide="zap"></i> Start Orchestration</button>
                </div>`}
                `; break;
            case 2:
                if (!State.plan) {
                    const mins = Math.floor(State.replanCountdown / 60);
                    const secs = State.replanCountdown % 60;
                    const timerText = `Wait ${mins}:${secs.toString().padStart(2, '0')} for Regenerate option`;
                    
                    reg.innerHTML = `
                        <div class="card" style="text-align:center; padding:80px">
                            <div class="thinking-container">
                                <div class="thinking-dots">
                                    <span class="thinking-dot"></span>
                                    <span class="thinking-dot"></span>
                                    <span class="thinking-dot"></span>
                                </div>
                                <p style="margin-top:20px; font-weight:600; font-size: 16px; color: var(--primary)">AI is thinking...</p>
                            </div>
                            <div id="replan-timer-container">
                                ${State.replanCountdown <= 0 
                                    ? `<button class="btn btn-outline" style="margin-top:30px; font-size:12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="refresh-cw"></i> Stuck? Force Re-trigger</button>` 
                                    : `<div class="regenerate-timer" id="replan-timer-display">${timerText}</div>`
                                }
                            </div>
                        </div>`;
                    
                    if (!State.replanTimer && State.replanCountdown > 0) {
                        MissionLogic.startReplanTimer();
                    }
                } else {
                    const isCompleted = State.taskStatus === 'completed';
                    reg.innerHTML = `
                    <div class="card" style="max-width:1400px; margin:0 auto; padding:32px">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px">
                            <h3 style="margin:0">Audit Execution Strategy</h3>
                            ${!isCompleted ? `<button class="btn btn-outline" style="font-size:12px; padding:8px 12px" onclick="MissionLogic.replanTask('${State.taskId}')"><i data-lucide="rotate-cw"></i> Regenerate</button>` : ''}
                        </div>
                        <div class="strategy-list" id="plan-steps-container">
                            ${State.plan.steps.map((s, i) => `
                                <div class="strategy-item ${s.step_type === 'lego' ? 'lego-matched' : 'dynamic-path'}">
                                    <div class="move-actions">
                                        <button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, -1)" ${(i === 0 || isCompleted) ? 'disabled' : ''}><i data-lucide="chevron-up"></i></button>
                                        <button class="mini-move-btn" onclick="MissionLogic.moveStep(${i}, 1)" ${(i === State.plan.steps.length - 1 || isCompleted) ? 'disabled' : ''}><i data-lucide="chevron-down"></i></button>
                                    </div>
                                    <div class="step-num">${i + 1}</div>
                                    <div class="step-input-box">
                                        ${s.step_type === 'lego' 
                                            ? `<div class="lego-badge"><i data-lucide="package"></i> Matched Block: ${s.action_name || s.lego_id}</div>` 
                                            : `<div class="dynamic-badge"><i data-lucide="sparkles"></i> AI Exploration Required</div>`
                                        }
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
                            <div class="logger-header" style="display:flex; align-items:center; justify-content:space-between; gap:12px">
                                <span>EXECUTION LOGS</span>
                                <button class="btn btn-red-outline btn-sm" onclick="MissionLogic.stopTask('${State.taskId}')"><i data-lucide="square"></i> Stop</button>
                            </div>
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
                let groupedTimeline = [];
                (State.timeline || []).forEach((h, i) => {
                    const last = groupedTimeline[groupedTimeline.length - 1];
                    // Group if same lego name, but NEVER group dynamic actions together into one step
                    if (h.lego && last && last.lego === h.lego) {
                        last.actions.push(h);
                    } else {
                        groupedTimeline.push({
                            lego: h.lego,
                            timestamp: h.timestamp,
                            action: h.action === 'lego' ? `Lego: ${h.params.action}` : h.action,
                            params: h.params,
                            actions: [h],
                            first_idx: i
                        });
                    }
                });

                const timelineHtml = groupedTimeline.map((g, i) => `
                    <div class="review-step" id="review-step-${g.first_idx}" data-time="${g.timestamp || 0}" style="display:flex; align-items:flex-start; gap:12px; padding:12px; ${g.lego ? 'border-left: 4px solid var(--success); background: #f0fdf4;' : ''}">
                        <input type="checkbox" class="extract-cb" data-idx="${g.first_idx}" style="margin-top:4px;">
                        <div style="flex:1;">
                            <div class="review-header" style="margin-bottom:4px; padding-bottom:4px; border:none; gap:8px;">
                                <span class="step-num">${i + 1}</span>
                                <strong style="color:var(--primary); font-size:14px;">${g.action}</strong>
                                ${g.lego ? `<span class="badge badge-green" style="font-size:9px; margin-left:4px">${g.actions.length} ops</span>` : ''}
                                <small style="margin-left:auto; color:var(--text-muted); font-family:var(--font-mono)">${g.timestamp ? g.timestamp.toFixed(1) + 's' : ''}</small>
                            </div>
                            <div style="font-size:12px; color:var(--text-secondary); word-break:break-all; font-family:var(--font-mono)">
                                ${g.lego ? `Pre-designed script execution` : JSON.stringify(g.params || {})}
                            </div>
                        </div>
                    </div>`).join('');

                let uiuxHtml = '';
                if (State.uiux) {
                    const s = State.uiux;
                    const statusClass = s.status === 'PASS' ? 'pass' : (s.status === 'FAIL' ? 'fail' : 'warning');
                    uiuxHtml = `
                        <div style="padding:20px;">
                            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px; padding-bottom:15px; border-bottom:1px solid var(--border)">
                                <div>
                                    <h4 style="margin:0; font-size:14px; color:var(--text-secondary)">OVERALL ASSESSMENT</h4>
                                    <div style="display:flex; align-items:center; gap:12px; margin-top:8px;">
                                        <span class="uiux-score-badge ${statusClass}">${s.status}</span>
                                        <span style="font-size:18px; font-weight:800; color:var(--text-primary)">Score: ${s.details && s.details.length ? (s.details.reduce((a,b)=>a+b.total_score,0)/s.details.length).toFixed(1) : 'N/A'}/40</span>
                                    </div>
                                </div>
                                <a href="/reports/${State.taskId}/ui_verification_report.md" target="_blank" class="btn btn-outline btn-sm">
                                    <i data-lucide="download"></i> Download Full Report
                                </a>
                            </div>

                            <h4 style="font-size:12px; color:var(--text-muted); text-transform:uppercase; margin-bottom:12px;">Agentic Findings</h4>
                            <div class="findings-list">
                                ${s.details.map(d => `
                                    <div style="margin-bottom:24px;">
                                        <div style="display:flex; align-items:center; gap:8px; margin-bottom:10px;">
                                            <span class="step-num" style="width:20px; height:20px; font-size:10px;">${d.action.split(':')[0]}</span>
                                            <strong style="font-size:13px;">${d.action}</strong>
                                            <span class="uiux-score-badge ${d.total_score>=30?'pass':(d.total_score>=15?'warning':'fail')}" style="margin-left:auto">${d.total_score}/40</span>
                                        </div>
                                        ${d.findings.map(f => `
                                            <div class="uiux-finding ${f.severity.toLowerCase()}">
                                                <strong>${f.dimension}</strong>: ${f.description}
                                            </div>
                                        `).join('')}
                                    </div>
                                `).join('')}
                            </div>
                        </div>
                    `;
                } else {
                    uiuxHtml = '<div style="text-align:center; padding:60px; color:var(--text-muted)"><i data-lucide="shield-alert" style="width:48px; height:48px; opacity:0.3; margin-bottom:16px;"></i><br>No UI/UX Analysis found for this mission.</div>';
                }

                if (!State.reviewSubTab) State.reviewSubTab = 'timeline';
                const videoUrl = State.taskVideoUrl || '';
                const videoPath = videoUrl.split('?')[0];
                const videoType = videoPath.endsWith('.webm') ? 'video/webm' : 'video/mp4';

                reg.innerHTML = `
                    <div class="execution-container">
                        <div class="execution-logger" style="width:400px; background:white; border-radius:var(--radius-md); display:flex; flex-direction:column;">
                            <div class="logger-header" style="background:#f1f5f9; color:var(--text-secondary); border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; padding:0 12px; height:48px; flex-shrink:0;">
                                <div style="display:flex; gap:16px; height:100%">
                                    <button class="tab-link ${State.reviewSubTab==='timeline'?'active':''}" onclick="MissionLogic.setReviewTab('timeline')" style="border:none; background:none; font-size:11px; font-weight:800; padding:0; height:100%; border-bottom:2px solid ${State.reviewSubTab==='timeline'?'var(--primary)':'transparent'}">TIMELINE</button>
                                    <button class="tab-link ${State.reviewSubTab==='uiux'?'active':''}" onclick="MissionLogic.setReviewTab('uiux')" style="border:none; background:none; font-size:11px; font-weight:800; padding:0; height:100%; border-bottom:2px solid ${State.reviewSubTab==='uiux'?'var(--primary)':'transparent'}">UI/UX ANALYSIS</button>
                                    ${State.pythonSource ? `<button class="tab-link ${State.reviewSubTab==='source'?'active':''}" onclick="MissionLogic.setReviewTab('source')" style="border:none; background:none; font-size:11px; font-weight:800; padding:0; height:100%; border-bottom:2px solid ${State.reviewSubTab==='source'?'var(--primary)':'transparent'}">VIEW SOURCE</button>` : ''}
                                </div>
                                ${State.reviewSubTab==='timeline' ? `<button class="btn btn-blue btn-xs" onclick="MissionLogic.extractToLego()"><i data-lucide="code"></i> Extract Lego</button>` : ''}
                            </div>
                            <div class="log-scroll review-timeline" style="padding:0; flex:1; overflow-y:auto;">
                                ${State.reviewSubTab === 'timeline' ? (timelineHtml || '<p style="text-align:center; padding:40px; color:var(--text-muted)">No timeline recorded.</p>') : 
                                  (State.reviewSubTab === 'source' ? `<pre style="background:#0d1117; color:#c9d1d9; padding:16px; font-family:var(--font-mono); font-size:11px; white-space:pre-wrap; margin:0; height:100%; box-sizing:border-box">${State.pythonSource}</pre>` : uiuxHtml)}
                            </div>
                        </div>
                        <div class="execution-viewer">
                            ${videoUrl ? `<video id="execution-video" controls class="viewer-img" style="background:#000">
                                <source src="${videoUrl}" type="${videoType}">
                                Your browser does not support the video tag.
                            </video>` : `<div class="viewer-img" style="background:#0f172a; color:white; display:flex; align-items:center; justify-content:center; text-align:center; padding:24px">Recording is not available for this mission.</div>`}
                            <div style="position:absolute; top:20px; right:20px">
                                <button class="btn btn-blue btn-sm" onclick="MissionLogic.saveAsCase()"><i data-lucide="archive"></i> Save as Case</button>
                            </div>
                        </div>
                    </div>`;

                setTimeout(() => {
                    MissionLogic.initVideoSync();
                    lucide.createIcons({ props: { query: '.execution-container' } });
                }, 100);
                break;
        }

        // Populate selects for review mode (Configuration view)
        const isReview = State.stage === 1 && State.taskId;
        if (isReview) {
            // Populate after a short delay to ensure DOM is ready
            setTimeout(() => {
                const gs = document.getElementById('groupSelect');
                const cs = document.getElementById('credSelect');
                const cms = document.getElementById('configMapSelect');

                console.log('Review mode - populating selects...', { gs, cs, cms, originalTask: State.originalTask });

                if (gs && cs && cms) {
                    Promise.all([
                        Auth.fetch('/groups/list').then(r => r.json()),
                        Auth.fetch('/credentials').then(r => r.json())
                    ]).then(([groups, credentials]) => {
                        console.log('Groups:', groups, 'Credentials:', credentials);

                        // Populate groups
                        gs.innerHTML = groups.map(g => `<option value="${g.id}" ${g.id === State.originalTask?.group_id ? 'selected' : ''}>${g.name}</option>`).join('');
                        console.log('Group select populated, current value:', gs.value);

                        // Filter credentials by group
                        const groupCredentials = credentials.filter(c => c.group_id === State.originalTask?.group_id);
                        cs.innerHTML = '<option value="">-- Manual --</option>' + groupCredentials.map(c =>
                            `<option value="${c.id}" ${c.id === State.originalTask?.credential_id ? 'selected' : ''}>${c.name}</option>`
                        ).join('');
                        console.log('Credential select populated, current value:', cs.value);

                        // Populate config maps for group
                        Auth.fetch('/config-maps').then(r => r.json()).then(maps => {
                            const filtered = maps.filter(m => m.group_id === State.originalTask?.group_id);
                            cms.innerHTML = '<option value="">-- None --</option>' + filtered.map(m =>
                                `<option value="${m.id}" ${m.id === State.originalTask?.config_map_id ? 'selected' : ''}>${m.name} (${m.filename})</option>`
                            ).join('');
                            console.log('ConfigMap select populated, current value:', cms.value);
                        });
                    });
                } else {
                    console.error('Could not find select elements');
                }
            }, 100);
        }

        // Only populate groups if not in review mode (review mode has its own population)
        const isReviewMode = State.stage === 1 && State.taskId;
        const gs = document.getElementById('groupSelect');
        if (gs && !isReviewMode) {
            Auth.fetch('/groups/list').then(r=>r.json()).then(data => gs.innerHTML = data.map(g=>`<option value="${g.id}">${g.name}</option>`).join(''));
        }
        lucide.createIcons({ props: { query: '#stage-region' } });

        // Re-render icons when failure details is toggled
        window.toggleFailureDetails = function() {
            const details = document.getElementById('failure-details');
            const toggle = document.getElementById('failure-toggle');
            if (details && toggle) {
                details.style.display = details.style.display === 'none' ? 'block' : 'none';
                toggle.textContent = toggle.textContent === 'Show less' ? 'Show more' : 'Show less';
                lucide.createIcons();
            }
        };
    }
};

const MissionLogic = {
    trackConfigChanges() {
        State.hasUnsavedChanges = true;
        const btn = document.getElementById('config-restart-button');
        if (btn) {
            btn.style.border = '2px solid var(--warning)';
            btn.style.background = 'rgba(245, 158, 11, 0.1)';
            btn.style.color = 'var(--warning)';
            btn.innerHTML = '<i data-lucide="refresh-cw"></i> Apply Changes & Re-Start';
            if (window.lucide) lucide.createIcons();
        }
    },
    async onPlatformTypeChange() {
        const type = document.querySelector('input[name="platformType"]:checked').value;
        const urlInput = document.getElementById('urlInput');
        
        if (type === 'web') {
            State.pendingMobileConfig = null;
            if (urlInput) {
                urlInput.disabled = false;
                urlInput.placeholder = "http://10.160.13.190";
                urlInput.value = "http://10.160.13.190";
            }
            this.updateTargetEnvironmentDisplay();
            return;
        }
        
        // Mobile selected
        if (urlInput) {
            urlInput.disabled = true;
            urlInput.value = "";
            urlInput.placeholder = "Mobile config: [Device] - [App Package]";
        }
        this.updateTargetEnvironmentDisplay();
        
        UI.toast('Fetching available mobile devices...', 'info', 'fetch_devices');
        await this.loadMobileDevices();
        this.showMobileConfigPopup();
    },
    async loadMobileDevices() {
        try {
            const devices = await (await Auth.fetch('/mobile/available-devices')).json();
            State.availableDevices = devices;
            UI.toast(`Found ${devices.length} mobile devices`, 'success', 'fetch_devices');
        } catch (e) {
            UI.toast('Error loading mobile devices', 'error');
        }
    },
    async showMobileConfigPopup() {
        const res = await Auth.fetch('/mobile/apps');
        const data = await res.json();
        const apps = data.items || [];
        const existing = State.pendingMobileConfig || {};
        const modalContent = `
            <div id="mobile-config-modal" style="width:450px">
                <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:12px">Mobile Mission Setup</h3>
                
                <div class="form-group" style="margin-bottom:20px">
                    <label style="font-weight:700; color:var(--text-secondary); margin-bottom:10px; display:block">Resource Type</label>
                    <div class="platform-toggle">
                        <label class="toggle-option">
                            <input type="radio" name="mobileProvider" value="emulator_cloud" ${existing.provider !== 'gads' ? 'checked' : ''} onchange="MissionLogic.updateDeviceList()">
                            <span>Cloud Emulator</span>
                        </label>
                        <label class="toggle-option">
                            <input type="radio" name="mobileProvider" value="gads" ${existing.provider === 'gads' ? 'checked' : ''} onchange="MissionLogic.updateDeviceList()">
                            <span>Real Device (GADS)</span>
                        </label>
                    </div>
                </div>

                <div class="form-group" style="margin-bottom:16px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Device</label>
                    <select id="mobile-device-select" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="MissionLogic.updateAppList()">
                        <option value="">-- Select Device --</option>
                    </select>
                </div>

                <div class="form-group" style="margin-bottom:16px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Application</label>
                    <select id="mobile-app-select" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="MissionLogic.onAppSelectChange()">
                        <option value="">-- Select Application --</option>
                        <option value="custom">-- Other (Enter Custom ID) --</option>
                    </select>
                    <input type="text" id="mobile-app-package" placeholder="e.g. com.fortinet.ftm" style="width:100%; padding:8px; margin-top:8px; display:none">
                </div>

                <div class="form-group" style="margin-bottom:24px">
                    <label style="font-weight:700; color:var(--text-secondary)">Install App (Optional APK/IPA)</label>
                    <input type="file" id="mobile-app-file" style="width:100%; margin-top:4px">
                </div>

                <div class="flex-row" style="justify-content:flex-end; gap:12px">
                    <button class="btn btn-outline" onclick="MissionLogic.cancelMobileConfig()">Cancel</button>
                    <button class="btn btn-blue" onclick="MissionLogic.submitMobileConfig()">Save Configuration</button>
                </div>
            </div>
        `;
        UI.modal(modalContent);
        State.predefinedApps = apps;
        this.updateDeviceList();
        this.applyExistingMobileConfigToModal(existing);
    },

    updateDeviceList() {
        const provider = document.querySelector('input[name="mobileProvider"]:checked').value;
        const select = document.getElementById('mobile-device-select');
        if (!select) return;

        const filtered = (State.availableDevices || []).filter(d => d.provider === provider);
        
        let html = '<option value="">-- Select Device --</option>';
        if (filtered.length === 0) {
            html = '<option value="">No devices available for this type</option>';
        } else {
            html += filtered.map(d => `<option value="${d.id}">${d.name} (${d.version}) [${d.platform.toUpperCase()}]</option>`).join('');
        }
        select.innerHTML = html;
        this.updateAppList();
    },

    applyExistingMobileConfigToModal(existing) {
        if (!existing || !existing.device_id) return;
        const devSelect = document.getElementById('mobile-device-select');
        if (devSelect) {
            devSelect.value = existing.device_id;
            this.updateAppList();
        }
        const appSelect = document.getElementById('mobile-app-select');
        const appInput = document.getElementById('mobile-app-package');
        if (appSelect && existing.app) {
            const hasOption = Array.from(appSelect.options).some(o => o.value === existing.app);
            appSelect.value = hasOption ? existing.app : 'custom';
            this.onAppSelectChange();
            if (!hasOption && appInput) appInput.value = existing.app;
        }
    },

    updateAppList() {
        const devSelect = document.getElementById('mobile-device-select');
        const appSelect = document.getElementById('mobile-app-select');
        if (!devSelect || !appSelect) return;

        const device = State.availableDevices.find(d => d.id === devSelect.value);
        if (!device) {
            appSelect.innerHTML = '<option value="">-- Select Device First --</option>';
            return;
        }

        const filteredApps = (State.predefinedApps || []).filter(a => a.platform === device.platform);
        let html = '<option value="">-- Select Application --</option>';
        html += filteredApps.map(a => `<option value="${a.package_id}">${a.name} (${a.package_id})</option>`).join('');
        html += '<option value="custom">-- Other (Enter Custom ID) --</option>';
        appSelect.innerHTML = html;
        this.onAppSelectChange();
    },

    onAppSelectChange() {
        const select = document.getElementById('mobile-app-select');
        const input = document.getElementById('mobile-app-package');
        if (!select || !input) return;

        if (select.value === 'custom') {
            input.style.display = 'block';
            input.value = "";
        } else {
            input.style.display = 'none';
            input.value = select.value;
        }
    },

    cancelMobileConfig() {
        UI.closeModal();
        if (!State.pendingMobileConfig) {
            const webRadio = document.querySelector('input[name="platformType"][value="web"]');
            if (webRadio) {
                webRadio.checked = true;
                const urlInput = document.getElementById('urlInput');
                if (urlInput) {
                    urlInput.disabled = false;
                    urlInput.placeholder = "http://...";
                }
            }
        }
        this.updateTargetEnvironmentDisplay();
    },

    submitMobileConfig() {
        const deviceId = document.getElementById('mobile-device-select').value;
        const appSelect = document.getElementById('mobile-app-select');
        const customInput = document.getElementById('mobile-app-package');
        const fileInput = document.getElementById('mobile-app-file');
        const provider = document.querySelector('input[name="mobileProvider"]:checked').value;

        if (!deviceId) {
            UI.toast('Please select a target device', 'warning');
            return;
        }

        const appPackage = appSelect.value === 'custom' ? customInput.value : appSelect.value;
        if (!appPackage && !fileInput.files.length) {
             UI.toast('Please select an app or upload a file', 'warning');
             return;
        }

        const device = State.availableDevices.find(d => d.id === deviceId);
        const app = (State.predefinedApps || []).find(a => a.package_id === appPackage);
        State.pendingMobileConfig = {
            device_id: deviceId,
            udid: device.udid || deviceId,
            appium_url: device.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            server_url: device.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            app: appPackage,
            provider: provider,
            platform: device.platform,
            device_label: `${device.name} (${device.version})`,
            app_label: app ? `${app.name} (${app.package_id})` : appPackage,
            app_file: (fileInput && fileInput.files.length > 0) ? fileInput.files[0] : null,
            capabilities: {
                "platformName": device.platform === 'android' ? "Android" : "iOS",
                "appium:udid": deviceId,
                "appium:app": appPackage,
                "appium:automationName": device.platform === 'android' ? "UiAutomator2" : "XCUITest"
            }
        };

        UI.closeModal();
        
        // Update URL input field with the configuration details
        const urlInput = document.getElementById('urlInput');
        if (urlInput) {
            urlInput.value = this.mobileConfigLabel(State.pendingMobileConfig);
            urlInput.disabled = true;
        }
        this.updateTargetEnvironmentDisplay();

        UI.toast('Mobile platform configured successfully', 'success');
    },

    editMobileConfig() {
        const mobileRadio = document.querySelector('input[name="platformType"][value="mobile"]');
        if (mobileRadio) mobileRadio.checked = true;
        this.loadMobileDevices().then(() => this.showMobileConfigPopup());
    },

    mobileConfigLabel(config) {
        if (!config) return '';
        const provider = config.provider === 'gads' ? 'Real Device' : 'Cloud Emulator';
        const device = config.device_label || config.device_id || 'No device';
        const app = config.app_label || config.app || 'No app';
        return `Mobile: ${provider} - ${device} - ${app}`;
    },

    updateTargetEnvironmentDisplay() {
        const platformType = document.querySelector('input[name="platformType"]:checked')?.value || 'web';
        const input = document.getElementById('urlInput');
        const summary = document.getElementById('mobile-config-summary');
        if (!input || !summary) return;

        if (platformType !== 'mobile') {
            input.style.display = 'block';
            summary.style.display = 'none';
            return;
        }

        input.style.display = 'none';
        summary.style.display = 'block';
        const config = State.pendingMobileConfig;
        if (!config) {
            summary.innerHTML = `
                <div style="display:flex; align-items:center; justify-content:space-between; gap:12px">
                    <div>
                        <div style="font-weight:800; font-size:13px">Mobile configuration required</div>
                        <div style="font-size:12px; color:var(--text-muted); margin-top:3px">Select a device or cloud target and application.</div>
                    </div>
                    <span class="badge badge-blue">Configure</span>
                </div>`;
            return;
        }

        const provider = config.provider === 'gads' ? 'Real Device (GADS)' : 'Cloud Emulator';
        const esc = (v) => String(v ?? '').replace(/[&<>"']/g, ch => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;'
        }[ch]));
        const device = esc(config.device_label || config.device_id || 'Unknown device');
        const app = esc(config.app_label || config.app || 'No app selected');
        const build = esc(config.app_file ? config.app_file.name : 'No build file');
        const appium = esc(config.server_url || config.appium_url || (config.provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : 'Runtime Appium'));
        const platform = esc(String(config.platform || '').toUpperCase());
        summary.innerHTML = `
            <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:12px">
                <div style="min-width:0">
                    <div style="font-weight:800; font-size:13px; margin-bottom:4px">${provider}</div>
                    <div style="font-size:12px; color:var(--text-secondary); line-height:1.55">
                        <div><strong>Device:</strong> ${device}</div>
                        <div><strong>Platform:</strong> ${platform}</div>
                        <div><strong>App:</strong> <span style="font-family:var(--font-mono); font-size:11px">${app}</span></div>
                        <div><strong>Appium:</strong> <span style="font-family:var(--font-mono); font-size:11px">${appium}</span></div>
                        <div><strong>Build:</strong> ${build}</div>
                    </div>
                </div>
                <span class="badge badge-blue" style="white-space:nowrap">Modify</span>
            </div>`;
    },
    goBack() { State.stage = 0; MissionView.render(); },
    setReviewTab(t) { State.reviewSubTab = t; MissionView.render(); },
    startReplanTimer() {
        if (State.replanTimer) clearInterval(State.replanTimer);
        State.replanCountdown = 300;
        State.replanTimer = setInterval(() => {
            State.replanCountdown--;
            const timerEl = document.getElementById('replan-timer-display');
            if (timerEl) {
                const mins = Math.floor(State.replanCountdown / 60);
                const secs = State.replanCountdown % 60;
                timerEl.innerText = `Wait ${mins}:${secs.toString().padStart(2, '0')} for Regenerate option`;
            }
            if (State.replanCountdown <= 0) {
                clearInterval(State.replanTimer);
                State.replanTimer = null;
                MissionView.render(); // Re-render to show the button
            }
        }, 1000);
    },
    applyCredential(sel) {
        const opt = sel.options[sel.selectedIndex];
        if (!opt.value) return;
        // Logic removed: do not append credentials to goal string
        UI.toast('Credential applied for execution phase', 'info', 'cred_applied');
    },
    async createNewTask() {
        const mode = document.querySelector('input[name="genMode"]:checked').value;
        const credVal = document.getElementById('credSelect').value;
        const configMapVal = document.getElementById('configMapSelect').value;
        const platformType = document.querySelector('input[name="platformType"]:checked').value;
        
        let platform = platformType;
        if (platformType === 'mobile' && State.pendingMobileConfig) {
            // Map the internal platform string based on provider/type
            if (State.pendingMobileConfig.provider === 'emulator_cloud') {
                platform = 'android_emulator';
            } else {
                platform = State.pendingMobileConfig.platform === 'android' ? 'android_real' : 'ios_real';
            }
        }

        const url = document.getElementById('urlInput').value;
        const goal = document.getElementById('goalInput').value;
        const mission = document.getElementById('missionInput').value;
        const groupId = parseInt(document.getElementById('groupSelect').value);

        if (!goal) {
            UI.toast('Please describe your goal', 'warning');
            return;
        }
        if (platformType === 'web' && (!url || !url.startsWith('http'))) {
            UI.toast('Please provide a valid URL', 'warning');
            return;
        }
        if (isNaN(groupId)) {
            UI.toast('Please select a target group', 'warning');
            return;
        }

        const basicData = { 
            url: url, 
            goal: goal, 
            mission: mission,
            group_id: groupId, 
            platform: platform,
            credential_id: credVal ? parseInt(credVal) : null,
            config_map_id: configMapVal ? parseInt(configMapVal) : null,
            is_public: document.getElementById('publicToggle').checked,
            enable_uiux: document.getElementById('uiuxToggle').checked,
            generation_mode: mode
        };

        const sendTaskRequest = async (formData) => {
            const resRaw = await Auth.fetch('/tasks', { method: 'POST', body: formData });
            const res = await resRaw.json();
            if (!resRaw.ok) {
                console.error('Task creation failed:', res);
                const detail = res.detail ? (typeof res.detail === 'string' ? res.detail : JSON.stringify(res.detail)) : resRaw.statusText;
                throw new Error(detail);
            }
            return res;
        };

        if (platformType === 'mobile') {
            if (!State.pendingMobileConfig) {
                UI.toast('Mobile platform not configured. Please select the platform again.', 'error');
                return;
            }
            
            const formData = new FormData();
            Object.entries(basicData).forEach(([k,v]) => {
                if (v !== null && v !== undefined) formData.append(k, v);
            });
            
            const mobileConfig = { ...State.pendingMobileConfig };
            const appFile = mobileConfig.app_file;
            delete mobileConfig.app_file;
            
            formData.append('platform_config', JSON.stringify(mobileConfig));
            if (appFile) {
                formData.append('app_file', appFile);
            }

            UI.toast('Initializing mobile mission...', 'info', 'init_mobile');
            try {
                const res = await sendTaskRequest(formData);
                State.taskId = res.task_id; State.stage = 0; MissionView.render();
                State.pendingMobileConfig = null;
                UI.toast('Mobile Task Dispatched', 'success');
            } catch (e) {
                UI.toast('Failed: ' + e.message, 'error');
            }
            return;
        }
        
        UI.toast('Initializing mission strategy...', 'info', 'init_mission');
        try {
            const formData = new FormData();
            Object.entries(basicData).forEach(([k,v]) => {
                if (v !== null && v !== undefined) formData.append(k, v);
            });
            const res = await sendTaskRequest(formData);
            State.taskId = res.task_id; State.plan = null; State.stage = 0; 
            State.timeline = [];
            State.replanCountdown = 300;
            if (State.replanTimer) clearInterval(State.replanTimer);
            State.replanTimer = null;
            MissionView.render(); UI.toast('Task Dispatched to AI Planner', 'success');
        } catch (e) {
            console.error('Task creation error:', e);
            UI.toast('Failed to create task: ' + e.message, 'error');
        }
    },
    async openTask(tid, targetStage) {
        const t = await (await Auth.fetch(`/tasks/${tid}`)).json();
        State.taskId = t.id;
        State.plan = t.plan;
        State.taskStatus = t.status;
        State.taskUrl = t.url;
        State.taskMission = t.mission;
        State.taskGoal = t.goal;
        State.taskVideoUrl = t.video_url || '';
        State.taskGroup = t.group || 'Global';
        State.taskCredential = t.credential ? t.credential.name : 'Manual';
        State.taskConfigMap = t.config_map ? t.config_map.name : 'None';
        // Store original values for change detection
        State.originalTask = {
            url: t.url,
            mission: t.mission,
            goal: t.goal,
            group_id: t.group_id,
            credential_id: t.credential_id,
            config_map_id: t.config_map_id,
            is_public: t.is_public,
            enable_uiux: t.enable_uiux || true,
            generation_mode: t.generation_mode || 'fuzzy'
        };
        State.hasUnsavedChanges = false; // Reset changes when opening a task
        // Go to target stage if specified, otherwise default to stage 1 (Configuration)
        State.stage = targetStage || 1;
        MissionView.render();

        
        // If it's an official case with an Allure report, redirect directly
        if (t.report_url && t.status === 'completed') {
            window.open(t.report_url, '_blank');
            // We still proceed to load it in case they want to see the local state
        }
        
        State.taskId = t.id; 
        
        // Normalize plan: ensure it has a .steps property if it's just a list
        let plan = t.plan;
        if (Array.isArray(plan)) {
            plan = { steps: plan };
        } else if (plan && !plan.steps) {
            // If it's an object but missing steps, handle gracefully
            plan = { steps: [] };
        }
        State.plan = plan;

        State.taskStatus = t.status;
        State.executionState = t.execution_state || null;
        State.taskUrl = t.url; State.taskGoal = t.goal; State.taskVideoUrl = t.video_url || '';
        State.stage = t.status === 'planning' ? 2 : (['running', 'recovering'].includes(t.status) ? 3 : (['completed', 'achieved', 'failed', 'stopped'].includes(t.status) ? 4 : 2));
        
        // Load report history for any task that has started
        if (['running', 'recovering', 'completed', 'achieved', 'failed', 'stopped'].includes(t.status)) {
            const report = await (await Auth.fetch(`/tasks/${tid}/report`)).json();
            State.history = report.history || [];
            State.timeline = report.timeline || [];
            State.uiux = report.uiux || null;
            State.failureReason = t.failure_reason || null;
            State.pythonSource = report.python_source || null;
            State.executionState = report.execution_state || State.executionState;
            State.taskVideoUrl = report.video_url || State.taskVideoUrl || '';
        } else {
            State.history = [];
            State.timeline = [];
            State.uiux = null;
            State.failureReason = null;
            State.pythonSource = null;
        }

        MissionView.render();
        // Don't auto-connect WebSocket, user needs to re-start from Configuration
    },
    setStage(s) {
        if (State.taskId) {
            // Allow navigation when mission is NOT running (can navigate freely for pending/completed/failed)
            const nonNavigableStates = ['running', 'recovering'];
            if (nonNavigableStates.includes(State.taskStatus)) {
                UI.toast(`Mission is ${State.taskStatus}, cannot change stage.`, 'warning');
                return;
            }
            // Check for unsaved changes in Configuration (stage 1) or Strategy (stage 2)
            if (State.hasUnsavedChanges && (State.stage === 1 || State.stage === 2)) {
                UI.confirm(`You have unsaved changes. Navigate away and discard changes?`, async () => {
                    // Reload original task data to discard changes
                    await MissionLogic.openTask(State.taskId, s);
                });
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
    async stopTask(tid) {
        UI.confirm(`Stop running mission?`, async () => {
            const res = await Auth.fetch(`/tasks/${tid}/stop`, { method: 'POST' });
            if (res.ok) {
                UI.toast('Mission stopped', 'success');
                if (State.taskId === tid) {
                    State.taskStatus = 'stopped';
                    State.stage = 4;
                    MissionView.render();
                } else {
                    MissionView.loadDashboardData();
                }
            }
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
    async createShareLink(tid) {
        const res = await Auth.fetch(`/tasks/${tid}/share-link`, { method: 'POST' });
        const data = await res.json();
        UI.showShareLink(data.share_url);
        const copied = await UI.copyToClipboard(data.share_url, { silent: true });
        if (copied) UI.toast('Public mission link copied', 'success');
        return data.share_url;
    },
    async openSharedTask(shareToken) {
        State.shareMode = true;
        State.shareToken = shareToken;
        const taskRes = await fetch(`/public/tasks/${shareToken}`);
        const t = await taskRes.json();
        if (!taskRes.ok) throw new Error(t.detail || 'Shared mission not found');

        State.taskId = t.id;
        State.taskStatus = t.status;
        State.executionState = t.execution_state || null;
        State.taskUrl = t.url;
        State.taskMission = t.mission;
        State.taskGoal = t.goal;
        State.taskVideoUrl = t.video_url || '';
        State.taskGroup = t.group || 'Shared';
        State.taskCredential = 'Hidden';
        State.taskConfigMap = 'Hidden';

        let plan = t.plan;
        if (Array.isArray(plan)) plan = { steps: plan };
        else if (plan && !plan.steps) plan = { steps: [] };
        State.plan = plan;
        State.stage = t.status === 'planning' ? 2 : (['running', 'recovering'].includes(t.status) ? 3 : (['completed', 'achieved', 'failed', 'stopped'].includes(t.status) ? 4 : 2));

        if (['running', 'recovering', 'completed', 'achieved', 'failed', 'stopped'].includes(t.status)) {
            const reportRes = await fetch(`/public/tasks/${shareToken}/report`);
            const report = await reportRes.json();
            if (!reportRes.ok) throw new Error(report.detail || 'Shared mission report not found');
            State.history = report.history || [];
            State.timeline = report.timeline || [];
            State.uiux = report.uiux || null;
            State.failureReason = t.failure_reason || null;
            State.pythonSource = null;
            State.executionState = report.execution_state || State.executionState;
            State.taskVideoUrl = report.video_url || State.taskVideoUrl || '';
        }

        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        const missionViewport = document.getElementById('mission-viewport');
        if (missionViewport) missionViewport.classList.add('active');
        MissionView.render();

        if (State.sharePoller) clearInterval(State.sharePoller);
        if (['running', 'recovering'].includes(State.taskStatus)) {
            State.sharePoller = setInterval(async () => {
                try {
                    await MissionLogic.openSharedTask(shareToken);
                    if (!['running', 'recovering'].includes(State.taskStatus) && State.sharePoller) {
                        clearInterval(State.sharePoller);
                        State.sharePoller = null;
                    }
                } catch (e) {
                    console.error(e);
                }
            }, 5000);
        }
    },
    async dispatchToMQ() {
        const uiuxToggle = document.getElementById('uiuxToggle');
        const enable_uiux = uiuxToggle ? uiuxToggle.checked : true;
        const body = {
            plan_data: State.plan,
            enable_uiux: enable_uiux
        };

        UI.toast('Dispatching mission...', 'info', 'dispatching');
        try {
            const res = await Auth.fetch(`/tasks/${State.taskId}/execute`, {
                method: 'POST',
                body: JSON.stringify(body)
            });
            if (res.ok) {
                State.hasUnsavedChanges = false; // Reset changes on success
                State.failureReason = null; // Clear old error info
                State.stage = 0; // Navigate to Mission Control
                MissionView.render();
                UI.toast('Mission Dispatched', 'success');
            }
        } catch (e) {
            console.error('Dispatch failed:', e);
            // Error toast is already shown by Auth.fetch
        }
    },
    async replanTask(tid) {
        UI.confirm(`Regenerate?`, async () => {
            const res = await Auth.fetch(`/tasks/${tid}/replan`, { method: 'POST' });
            if (res.ok) { 
                UI.toast('Triggered', 'success'); 
                if (State.taskId === tid) { 
                    State.plan = null; 
                    State.stage = 2; 
                    State.timeline = []; // Clear timeline
                    // Reset replan timer
                    State.replanCountdown = 300;
                    if (State.replanTimer) clearInterval(State.replanTimer);
                    State.replanTimer = null;

                    MissionView.render(); 
                    this.connectWebSocket(tid); 
                } else MissionView.loadDashboardData(); 
            }
        });
    },
    // Re-start orchestration with changed config
    async restartOrchestration() {
        const urlInput = document.getElementById('urlInput');
        const missionInput = document.getElementById('missionInput');
        const goalInput = document.getElementById('goalInput');
        const uiuxToggle = document.getElementById('uiuxToggle');
        const publicToggle = document.getElementById('publicToggle');
        const groupSelect = document.getElementById('groupSelect');
        const credSelect = document.getElementById('credSelect');
        const configMapSelect = document.getElementById('configMapSelect');

        const p = {
            url: urlInput ? urlInput.value : State.taskUrl,
            mission: missionInput ? missionInput.value : State.taskMission,
            goal: goalInput ? goalInput.value : State.taskGoal,
            enable_uiux: uiuxToggle ? uiuxToggle.checked : true,
            is_public: publicToggle ? publicToggle.checked : false,
            group_id: groupSelect ? parseInt(groupSelect.value) : null,
            credential_id: credSelect ? (credSelect.value ? parseInt(credSelect.value) : null) : null,
            config_map_id: configMapSelect ? (configMapSelect.value ? parseInt(configMapSelect.value) : null) : null
        };

        if (isNaN(p.group_id)) {
            UI.toast('Please select a target group', 'warning');
            return;
        }

        UI.toast('Restarting orchestration...', 'info');
        try {
            console.log('[restartOrchestration] Sending replan request for task:', State.taskId);
            const res = await Auth.fetch(`/tasks/${State.taskId}/replan`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(p)
            });
            
            if (!res.ok) {
                const err = await res.json();
                const detail = err.detail ? (typeof err.detail === 'string' ? err.detail : JSON.stringify(err.detail)) : res.statusText;
                throw new Error(detail);
            }

            console.log('[restartOrchestration] Replan request succeeded, navigating to stage 0');
            // Success - reset state and navigate to Mission Control
            State.hasUnsavedChanges = false;
            State.plan = null;
            State.failureReason = null; // Clear old error info
            State.stage = 0; // Navigate to Mission Control (stage 0)
            console.log('[restartOrchestration] State.stage set to 0, calling MissionView.render()');
            MissionView.render();
            UI.toast('Orchestration restarted', 'success');
        } catch (e) {
            console.error('[restartOrchestration] Error:', e);
            UI.toast('Failed to restart: ' + e.message, 'error');
        }
    },
    updateStep(index, val) {
        State.plan.steps[index].description = val;
        State.hasUnsavedChanges = true;
    },
    removeStep(index) {
        State.plan.steps.splice(index, 1);
        MissionView.render();
    },
    addStep() {
        if (!State.plan) State.plan = { steps: [] };
        State.plan.steps.push({ description: "New step...", expected_result: "" });
        MissionView.render();
    },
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
                    document.querySelector('.side-btn[data-tab="tab-test-cases"]').click();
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
    initVideoSync() {
        const video = document.getElementById('execution-video');
        if (!video) return;

        video.ontimeupdate = () => {
            const time = video.currentTime;
            let activeIdx = -1;
            const steps = document.querySelectorAll('.review-step');

            // Find the last step whose timestamp is <= current video time
            steps.forEach((el, i) => {
                const stepTime = parseFloat(el.dataset.time);
                if (time >= stepTime) {
                    activeIdx = i;
                }
            });

            steps.forEach((el, i) => {
                if (i === activeIdx) {
                    el.classList.add('active');
                    // Optional: auto-scroll to active element
                    el.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
                } else {
                    el.classList.remove('active');
                }
            });
        };
    },
    async extractToLego() {
        const checkboxes = document.querySelectorAll('.extract-cb:checked');
        if (checkboxes.length === 0) {
            UI.toast('Please select at least one step to extract.', 'warning');
            return;
        }

        const selectedSteps = Array.from(checkboxes).map(cb => {
            const idx = parseInt(cb.dataset.idx);
            return State.timeline[idx];
        });

        UI.prompt('Extract to Lego Block', [
            { id: 'service_name', label: 'Service Name', type: 'text', placeholder: 'e.g. web, fortimail, fgt' },
            { id: 'action_name', label: 'Action Name', type: 'text', placeholder: 'e.g. create_admin_user' },
            { id: 'description', label: 'Description', type: 'text', placeholder: 'Describe what this block does...' }
        ], async (vals) => {
            if (!vals.service_name || !vals.action_name || !vals.description) {
                UI.toast('All fields are required.', 'error');
                return;
            }

            UI.toast('Lego Forge is compiling Python code...', 'info', 'forge_loading');
            try {
                const res = await Auth.fetch('/compiler/extract', {
                    method: 'POST',
                    body: JSON.stringify({
                        service_name: vals.service_name,
                        action_name: vals.action_name,
                        description: vals.description,
                        steps: selectedSteps
                    })
                });

                const data = await res.json();
                if (res.ok && data.status === 'success') {
                    UI.toast('Lego block compiled successfully!', 'success');
                    console.log("Compiled Code:\\n", data.code);
                    // Optionally show the code in a modal to the user
                    UI.modal(`<div style="width:700px; padding:20px;">
                        <h3 style="margin-top:0; color:var(--success);"><i data-lucide="check-circle"></i> Compiled Successfully</h3>
                        <p style="font-size:13px; color:var(--text-secondary)">Saved to <code>${data.file_path}</code>. It is now <strong>immediately available</strong> in the workshop.</p>
                        <pre style="background:#0d1117; color:#c9d1d9; padding:16px; border-radius:8px; font-family:var(--font-mono); font-size:12px; overflow-x:auto;">${data.code}</pre>
                    </div>`);                    lucide.createIcons();
                } else {
                    UI.toast(data.detail || data.message || 'Failed to compile Lego block.', 'error');
                }
            } catch (e) {
                UI.toast('Network error during compilation.', 'error');
                console.error(e);
            }
        });
    },
    viewHistoryImage(dir) {        if (State.history.length === 0) return;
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
            if(d.plan_step_desc && !d.is_internal) {
                State.history.push({ action: d.action, desc: d.plan_step_desc, screenshot: d.screenshot, thought: d.thought, timestamp: new Date().toLocaleTimeString() });
                if(logs) {
                    const div = document.createElement('div');
                    div.className='log-entry';
                    div.innerHTML=`<strong>${d.action}</strong><br><small>${d.plan_step_desc}</small>${d.thought ? `<div style="font-size:10px; color:var(--text-muted); margin-top:4px; font-style:italic; opacity:0.8">${d.thought}</div>` : ''}`;
                    logs.prepend(div);
                }
                if (State.viewerIndex === -1) this.updateViewerUI(); // Only update UI if in LIVE mode
            }
            if(d.status === 'recovering') {
                State.taskStatus = 'recovering';
                State.executionState = {
                    ...(State.executionState || {}),
                    recovery_attempts: d.recovery_attempts,
                    failure_category: d.failure_category,
                    last_error: d.error
                };
                MissionView.render();
            }
            if(d.status === 'completed') {
                State.taskVideoUrl = d.video_url || State.taskVideoUrl || '';
                State.taskStatus = 'completed';
                State.stage = 4;
                MissionView.render();
            }
            if(d.status === 'achieved') {
                State.taskVideoUrl = d.video_url || State.taskVideoUrl || '';
                State.taskStatus = 'achieved';
                State.stage = 4;
                MissionView.render();
            }
            if(d.status === 'failed') {
                State.taskVideoUrl = d.video_url || State.taskVideoUrl || '';
                State.taskStatus = 'failed';
                State.failureReason = d.error || State.failureReason;
                State.stage = 4;
                MissionView.render();
            }
            if(d.status === 'stopped') {
                State.taskVideoUrl = d.video_url || State.taskVideoUrl || '';
                State.taskStatus = 'stopped';
                State.failureReason = d.error || State.failureReason;
                State.stage = 4;
                MissionView.render();
            }
        };
    }
};

const Onboarding = {
    steps: [
        { selector: '.sidebar-brand', title: 'AUTO CORE', content: 'AUTO CORE is the shared workspace for building, running, and reviewing reusable automation. The left menu is grouped by workflow: author tests, run tests, manage resources, and configure settings.' },
        { selector: '.nav-group:nth-child(1) .nav-parent', title: 'Tests', content: 'Use this group when you are creating, planning, composing, or generating automation.' },
        { selector: '.side-btn[data-tab="tab-test-cases"]', title: 'Test Cases', content: 'Open saved test cases for editing, running, reports, and maintenance.' },
        { selector: '.side-btn[data-tab="tab-batch-planner"]', title: 'Batch Planner', content: 'Upload test ideas, generate planner targets, review the steps, approve them, and dispatch them as a batch.' },
        { selector: '.side-btn[data-tab="tab-craft-space"]', title: 'Craft Space', content: 'Assemble reusable Lego blocks, credentials, and tools into stable test flows.' },
        { selector: '.side-btn[data-tab="tab-task"]', title: 'AI Assist', content: 'Generate a mission from a goal, project, credentials, ConfigMap, and target environment. The planner prefers verified Lego blocks and falls back to dynamic exploration only when needed.' },
        { selector: '.nav-group:nth-child(2) .nav-parent', title: 'Runners', content: 'Use this group after a test case exists. Run Test launches saved cases against a selected web or mobile environment; Test Runs tracks execution history.' },
        { selector: '.side-btn[data-tab="tab-runners"]', title: 'Run Test', content: 'Pick a project, choose web or mobile, bind runtime variables like device/Appium settings, select a saved case, and dispatch it.' },
        { selector: '.side-btn[data-tab="tab-test-runs"]', title: 'Test Runs', content: 'Review test-case executions, filter by project, open run details, and jump to generated Allure reports when available.' },
        { selector: '.side-btn[data-tab="tab-history"]', title: 'Mission History', content: 'Review AI mission executions, timelines, generated source, UI/UX checks, and failure context from exploratory runs.' },
        { selector: '.nav-group:nth-child(3) .nav-parent', title: 'Resources', content: 'Manage reusable inputs for automation: credential vault entries, OTP mailboxes, POP3 server settings, and project ConfigMaps.' },
        { selector: '.side-btn[data-tab="tab-credentials"]', title: 'Credentials', content: 'Store product logins, OTP-only mailboxes, and POP3 server details. Credentials can be used by missions and Craft Space blocks.' },
        { selector: '.side-btn[data-tab="tab-knowledge"]', title: 'ConfigMap', content: 'Upload or maintain project-specific configuration and reference data that the planner can use while generating flows.' },
        { selector: '.nav-group:nth-child(4) .nav-parent', title: 'Settings', content: 'Use settings for account-level controls and support/API request workflows.' },
        { selector: '.side-btn[data-tab="tab-profile"]', title: 'Accounts', content: 'Manage your profile settings and account-level preferences.' },
        { selector: '.side-btn[data-tab="tab-community"]', title: 'API Request', content: 'Submit requests, issues, or API-related feedback directly from the product workspace.' },
        { selector: '#user-display', title: 'Current User', content: 'This shows your signed-in user and permissions. Use logout when switching accounts or groups.' }
    ],
    tabTours: {
        'tab-task': [
            { selector: '.header-title-box', title: 'AI Assist Dashboard', content: 'AI Assist is for AI-authored missions. Start here when you want the system to plan from a natural-language goal.' },
            { selector: '.btn-header', title: 'New Mission', content: 'Create a mission draft. You will choose project context, credentials, platform, target, generation mode, and UI/UX analysis settings before launch.' },
            { selector: '#taskSearch', title: 'Search Missions', content: 'Find previous missions by goal or identifier. This is useful when comparing regenerated plans or debugging a failed flow.' },
            { selector: '#statusFilter', title: 'Status Filter', content: 'Filter planning, running, recovering, completed, achieved, failed, and stopped missions.' },
            { selector: '#task-table-body', title: 'Mission List', content: 'Open mission details, share links, regenerate plans, or inspect completed reports and source output.' }
        ],
        'tab-mission-config': [
            { selector: '#groupSelect', title: 'Project Context', content: 'Select the project/group. This scopes credentials, ConfigMaps, Lego blocks, and generated cases.' },
            { selector: '#credSelect', title: 'Credentials', content: 'Pick a vault entry. It may contain a product login, an OTP-only mailbox, or both. OTP entries can include a POP3 server.' },
            { selector: '#urlInput', title: 'Target Environment', content: 'For web runs, enter the base URL. For mobile runs, configure the device, app, Appium, and build file through the mobile setup dialog.' },
            { selector: '#goalInput', title: 'Goal', content: 'Describe the expected business outcome. Include object names, verification needs, and cleanup expectations when possible.' },
            { selector: 'input[name="genMode"]', title: 'Generation Mode', content: 'Fuzzy is faster for common UI work. Precise leans harder on project knowledge and verified blocks for product-specific flows.' },
            { selector: '#uiuxToggle', title: 'UI/UX Analysis', content: 'Enable this when you want extra visual and usability checks during execution.' },
            { selector: '.btn-blue', title: 'Start Planning', content: 'Launch the mission. The planner chooses matching Lego blocks first, then uses dynamic exploration for missing steps.' }
        ],
        'tab-knowledge': [
            { selector: '.header-title-box', title: 'ConfigMap Resources', content: 'ConfigMaps store project-specific data and reference content used by planning and execution.' },
            { selector: '#kb-upload-zone', title: 'Upload Resources', content: 'Upload supported files for indexing. These resources help the planner reason about product-specific setup and verification.' },
            { selector: '#kb-file-list', title: 'Resource Library', content: 'Review, search, and maintain uploaded resources available to your project.' }
        ],
        'tab-credentials': [
            { selector: '.btn-header', title: 'Add Credential', content: 'Create product login credentials, OTP-only mailbox credentials, or a combined entry. Product username/password are optional when only OTP activation mail is needed.' },
            { selector: '#cred-table-container', title: 'Credential Vault', content: 'Manage product logins, OTP email passwords, and POP3 server values. The default POP3 server is pop.gmail.com and can be changed per credential.' }
        ],
        'tab-test-cases': [
            { selector: '#case-search', title: 'Search Cases', content: 'Find saved cases by name, goal, project, or tags before editing or running them.' },
            { selector: '#tab-test-cases .library-table', title: 'Saved Cases', content: 'Open case details, preview generated source, disable outdated cases, or move into Craft Space to create new ones.' }
        ],
        'tab-craft': [
            { selector: '.browser-tabs', title: 'Pick Source', content: 'Use Test to pick saved cases and verified Lego actions, Tool to add agentic helpers such as OTP/UI analysis, and Cred to bind vault entries.' },
            { selector: '#registry-list', title: 'Pick Blocks', content: 'Click registry items to add them to the canvas. Blocks expose typed parameters and may use placeholders for runner-time values.' },
            { selector: '#skills-area', title: 'Active Tools', content: 'Tool selections appear here. These agentic helpers are available to the assembled flow.' },
            { selector: '#composed-canvas', title: 'Assembly Canvas', content: 'Build the execution order here. Each step can be moved, deleted, or configured.' },
            { selector: '.step-btn', title: 'Configure Step', content: 'Use the edit button on a step to set parameters, bind credentials, or use placeholders like runner-selected mobile device values.' },
            { selector: '#flow-overview', title: 'Execution Map', content: 'This summarizes the final flow so you can review order and dependencies before saving.' },
            { selector: '.ai-builder-panel', title: 'AI Tool', content: 'Describe the flow you want and let AI Test Builder assemble candidate steps using available blocks and project context.' },
            { selector: '.assembly-actions', title: 'Save Case', content: 'Preview source, clear the draft, or save the assembled flow back to Test Cases.' }
        ],
        'tab-runners': [
            { selector: '.header-title-box', title: 'Run Test', content: 'Run Test executes saved cases against a selected environment. Use it when the test design is already in the library.' },
            { selector: '#runner-project-select', title: 'Project', content: 'Choose the project to filter available test cases and resource bindings.' },
            { selector: '.type-toggle', title: 'Test Type', content: 'Switch between web and mobile execution. Mobile runs can bind a runtime device, Appium URL, app package, and uploaded build.' },
            { selector: '#runner-url', title: 'Web Target', content: 'For web tests, set the target base URL used by the selected case.' },
            { selector: '.runner-upload-zone', title: 'Mobile Build', content: 'For mobile tests, upload an APK, AAB, or IPA when the run should install a specific build.' }
        ],
        'tab-test-runs': [
            { selector: '.header-title-box', title: 'Test Runs', content: 'This dashboard tracks executions started from Run Test.' },
            { selector: '#test-run-project-filter', title: 'Project Filter', content: 'Filter run history to one project or review all projects together.' },
            { selector: '#test-runs-table-container', title: 'Run Table', content: 'See status, duration, project, details, generated reports, and cleanup actions for each run.' },
            { selector: '#test-runs-pagination', title: 'Pagination', content: 'Adjust page size and move through long run history.' }
        ],
        'tab-profile': [
            { selector: '.header-title-box', title: 'Account Settings', content: 'Manage account-level settings such as profile details and password changes.' },
            { selector: '#profile-content', title: 'Profile Controls', content: 'Review and update the settings available to your account.' }
        ],
        'tab-community': [
            { selector: '.header-title-box', title: 'API Request', content: 'Use this area to submit requests, report issues, or communicate API-related needs.' },
            { selector: '#issue-content-area', title: 'Request Center', content: 'Create and review requests with enough context for follow-up.' }
        ]
    },
    currentIndex: 0,
    currentTabSteps: [],
    overlay: null, highlight: null, popup: null,

    async init() {
        // Check server-side onboarding status
        try {
            const profile = await Auth.fetch('/user/profile').then(r => r.json());
            if (profile.onboarding_dismissed) {
                console.log('Onboarding dismissed on server, skipping');
                return;
            }
        } catch (e) {
            console.error('Failed to check onboarding status:', e);
        }
        // Server allows, start the tour
        setTimeout(() => this.start(), 1500);
    },

    start(steps = null) {
        this.currentIndex = 0;
        this.currentTabSteps = steps || this.steps;
        this.renderOverlay();
        this.showStep();
    },

    async startTabTour(tab) {
        // Check server-side onboarding status first
        try {
            const profile = await Auth.fetch('/user/profile').then(r => r.json());
            if (profile.onboarding_dismissed) return;
        } catch (e) { console.error(e); }
        // Check tab-specific localStorage
        const user = State.user || 'anonymous';
        if (localStorage.getItem(`tour_done_${tab}_${user}`)) return;
        const steps = this.tabTours[tab];
        if (steps) {
            this.start(steps);
            localStorage.setItem(`tour_done_${tab}_${user}`, 'true');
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

        // Force scroll into view to ensure coordinates are relative to current viewport
        el.scrollIntoView({ behavior: 'instant', block: 'center' });

        setTimeout(() => {
            const rect = el.getBoundingClientRect();
            this.highlight.style.top = `${rect.top - 5}px`;
            this.highlight.style.left = `${rect.left - 5}px`;
            this.highlight.style.width = `${rect.width + 10}px`;
            this.highlight.style.height = `${rect.height + 10}px`;

            let popTop = rect.bottom + 15;
            let popLeft = rect.left;

            // Flip popup to top if it would go off bottom
            if (popTop + 250 > window.innerHeight) {
                popTop = rect.top - 260;
            }
            // Ensure popTop is at least 10px from top
            popTop = Math.max(10, popTop);

            // Ensure horizontal bounds
            if (popLeft + 380 > window.innerWidth) {
                popLeft = Math.max(10, window.innerWidth - 400);
            }

            this.popup.style.top = `${popTop}px`;
            this.popup.style.left = `${popLeft}px`;
            this.popup.innerHTML = `
                <h3><i data-lucide="sparkles" style="width:18px; color:var(--primary)"></i> ${step.title}</h3>
                <p>${step.content}</p>
                <div class="tour-actions">
                    <div class="tour-footer">
                        <button class="tour-btn tour-btn-text" onclick="Onboarding.neverShow()">Never show</button>
                        <button class="tour-btn tour-btn-text" onclick="Onboarding.dismiss()">Dismiss All</button>
                        ${this.currentIndex > 0 ? '<button class="tour-btn" onclick="Onboarding.prev()">Prev</button>' : ''}
                        <button class="tour-btn tour-btn-primary" onclick="Onboarding.next()">
                            ${this.currentIndex === this.currentTabSteps.length - 1 ? 'Got it' : 'Next'}
                        </button>
                    </div>
                </div>`;
            lucide.createIcons({ props: { query: '.tour-popup' } });
        }, 100); // Small delay to wait for scroll to settle
    },
    next() {
        if (this.currentIndex < this.currentTabSteps.length - 1) { this.currentIndex++; this.showStep(); }
        else { this.end(); }
    },

    prev() { if (this.currentIndex > 0) { this.currentIndex--; this.showStep(); } },
    async neverShow() {
        console.log('Onboarding.neverShow: dismissing for user', State.user);
        try {
            await Auth.fetch('/user/onboarding/dismiss', { method: 'POST' });
        } catch (e) {
            console.error('Failed to dismiss onboarding:', e);
        }
        this.end();
    },
    async dismiss() {
        console.log('Onboarding.dismiss: dismissing for user', State.user);
        try {
            await Auth.fetch('/user/onboarding/dismiss', { method: 'POST' });
        } catch (e) {
            console.error('Failed to dismiss onboarding:', e);
        }
        this.end();
    },
    end() { if (this.overlay) { this.overlay.remove(); this.highlight.remove(); this.popup.remove(); this.overlay = null; } }
};

const Auth = {
    getHeaders() { return { 'Authorization': `Bearer ${State.token}`, 'Content-Type': 'application/json' }; },
    decodeTokenPayload(token) {
        const payloadPart = token?.split('.')[1];
        if (!payloadPart) throw new Error('Malformed authentication token');
        const base64 = payloadPart.replace(/-/g, '+').replace(/_/g, '/');
        const padded = base64.padEnd(base64.length + ((4 - base64.length % 4) % 4), '=');
        return JSON.parse(atob(padded));
    },
    async fetch(url, options = {}) {
        if (!State.token) {
            UI.toast('Authentication required. Please log in again.', 'error');
            throw new Error("No authentication token");
        }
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
                let detail = data.detail || res.statusText;
                if (Array.isArray(detail)) {
                    detail = detail.map(d => `${d.loc?.[1] || d.type}: ${d.msg}`).join(', ');
                } else if (typeof detail === 'object') {
                    detail = JSON.stringify(detail);
                }
                if (!options.skipToast) UI.toast(detail, 'error');
                throw new Error(detail);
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

        const adminSection = document.querySelector('.admin-only');

        if (userBtn) userBtn.style.display = isAdmin ? 'flex' : 'none';
        if (groupBtn) groupBtn.style.display = isAdmin ? 'flex' : 'none';
        if (toolBtn) toolBtn.style.display = isAdmin ? 'flex' : 'none';
        if (adminSection) adminSection.style.display = isAdmin ? 'block' : 'none';
        MissionView.render();
    },
    logout() {
        localStorage.clear();
        // Use replace() to prevent back button from returning to app
        window.location.replace("/static/login.html");
    },
    async checkAIServerStatus() {
        try {
            const res = await this.fetch('/health/ai-server', { skipToast: true });
            const data = await res.json();
            const dot = document.getElementById('ai-status-dot'), text = document.getElementById('ai-status-text');
            if (dot && text) {
                const label = data.status === 'connected'
                    ? 'AI Server Online'
                    : data.status === 'unstable'
                        ? 'AI Server Slow'
                        : 'AI Server Offline';
                const details = data.msg || data.error || (data.model ? `Model: ${data.model}` : 'AI Server Status');
                dot.className = `status-dot ${data.status}`;
                dot.title = details;
                text.textContent = label;
                text.title = details;
                text.style.color = data.status === 'disconnected' ? 'var(--danger)' : 'rgba(255,255,255,0.4)';
            }
        } catch (e) {}
    },
    init() {
        const shareToken = new URLSearchParams(window.location.search).get('share');
        if (shareToken) {
            State.shareMode = true;
            State.shareToken = shareToken;
            MissionLogic.openSharedTask(shareToken).catch(e => {
                console.error(e);
                UI.toast(e.message || 'Shared mission unavailable', 'error');
            });
            return;
        }
        State.token = localStorage.getItem('token');
        if (State.token) {
            let payload;
            try {
                payload = this.decodeTokenPayload(State.token);
            } catch (e) {
                console.error("Token Init Error:", e);
                this.logout();
                return;
            }
            State.user = payload.sub || localStorage.getItem('username') || 'User';
            // Force sync role from token if missing or mismatched
            const tokenRole = payload.role;
            if (tokenRole) {
                State.role = tokenRole;
                localStorage.setItem('role', tokenRole);
            } else {
                State.role = localStorage.getItem('role') || 'user';
            }
            console.log("Auth Init:", { user: State.user, role: State.role });
            try {
                this.showMainUI();
            } catch (e) {
                console.error("UI Init Error:", e);
                UI.toast('Failed to initialize workspace. Check console for details.', 'error');
            }
            Onboarding.init();  // Now async, checks server for onboarding status
            this.checkAIServerStatus();
            setInterval(() => this.checkAIServerStatus(), 10000);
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
        if (t !== 'tab-batch-planner' && window.CaseArchive) CaseArchive.stopBatchPolling();
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        document.querySelectorAll('.side-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const target = (t === 'tab-task') ? document.getElementById('mission-viewport') : document.getElementById(t);
        if (target) target.classList.add('active');
        if (t === 'tab-task') { Generator.load(); Onboarding.startTabTour('tab-task'); }
        else if (t === 'tab-test-cases') { CaseArchive.view = 'missions'; CaseArchive.load(); setTimeout(() => Onboarding.startTabTour('tab-test-cases'), 500); }
        else if (t === 'tab-batch-planner') { CaseArchive.view = 'batch'; CaseArchive.load(); }
        else if (t === 'tab-craft-space') { CaseArchive.view = 'legos'; CaseArchive.load(); setTimeout(() => Onboarding.startTabTour('tab-craft'), 500); }

        else if (t === 'tab-knowledge') { ConfigMap.load(); setTimeout(() => Onboarding.startTabTour('tab-knowledge'), 500); }
        else if (t === 'tab-credentials') { CredentialsVault.load(); setTimeout(() => Onboarding.startTabTour('tab-credentials'), 500); }
        else if (t === 'tab-community') { CommunityCenter.load(); setTimeout(() => Onboarding.startTabTour('tab-community'), 500); }
        else if (t === 'tab-profile') { ProfileView.load(); setTimeout(() => Onboarding.startTabTour('tab-profile'), 500); }
        else if (t === 'tab-admin-users') AdminPanel.load('users');
        else if (t === 'tab-admin-groups') AdminPanel.load('groups');
        else if (t === 'tab-admin-mobile-apps') AdminPanel.load('mobile-apps');
        else if (t === 'tab-admin-logs') AdminPanel.load('logs');
        else if (t === 'tab-runners') { Runners.load(); setTimeout(() => Onboarding.startTabTour('tab-runners'), 500); }
        else if (t === 'tab-test-runs') { TestRunsTab.load(); setTimeout(() => Onboarding.startTabTour('tab-test-runs'), 500); }
        else if (t === 'tab-history') { HistoryTab.load(); }
        else if (t === 'tab-admin-tools') ToolManagement.load();
    };
});

const Generator = {
    load() {
        MissionView.render();
    }
};

const CaseArchive = {
    view: 'missions',
    page: 1,
    pageSize: 8,
    filters: { search: '', project: '', tag: '', status: '', reviewer: '' },
    batchFiltersOpen: false,

    containerIdForView(view = this.view) {
        if (view === 'batch') return 'tab-batch-planner';
        if (view === 'legos') return 'tab-craft-space';
        return 'tab-test-cases';
    },

    async load() {
        window.CaseArchive = CaseArchive;
        const requestedView = this.view;
        // Restore state from localStorage
        const savedState = localStorage.getItem('caseArchive_filters');
        if (savedState) {
            try {
                const parsed = JSON.parse(savedState);
                // Support both old flat structure and new nested structure
                if (parsed.filters) {
                    // New nested structure
                    this.filters = {
                        search: parsed.filters?.search || '',
                        project: parsed.filters?.project || '',
                        tag: parsed.filters?.tag || '',
                        status: parsed.filters?.status || '',
                        reviewer: parsed.filters?.reviewer || ''
                    };
                    this.view = ['missions', 'batch', 'legos'].includes(requestedView) ? requestedView : (parsed.view || 'missions');
                    this.page = parsed.page || 1;
                } else {
                    // Old flat structure - for backward compatibility
                    this.filters = {
                        search: parsed?.search || '',
                        project: parsed?.project || '',
                        tag: parsed?.tag || '',
                        status: parsed?.status || '',
                        reviewer: parsed?.reviewer || ''
                    };
                    this.view = ['missions', 'batch', 'legos'].includes(requestedView) ? requestedView : (parsed?.view || 'missions');
                    this.page = parsed?.page || 1;
                }
            } catch(e) {
                console.warn('Failed to parse saved state, using defaults:', e);
                localStorage.removeItem('caseArchive_filters');
                this.filters = { search: '', project: '', tag: '', status: '', reviewer: '' };
                this.view = ['missions', 'batch', 'legos'].includes(requestedView) ? requestedView : 'missions';
                this.page = 1;
            }
        } else {
            this.view = ['missions', 'batch', 'legos'].includes(requestedView) ? requestedView : 'missions';
            this.page = 1;
        }

        await this.list();
        this.render();
    },
    async switchView(v) {
        this.view = v;
        this.page = 1;
        if (v !== 'batch') this.stopBatchPolling();
        this.saveArchiveState();
        const tabId = this.containerIdForView(v);
        const btn = document.querySelector(`.side-btn[data-tab="${tabId}"]`);
        if (btn) btn.click();
        else {
            await this.list();
            this.render();
        }
    },
    async list() {
        try {
            if (this.view === 'batch') {
                const targetsRes = await Auth.fetch('/test-cases/batch/targets');
                State.batchTargets = await targetsRes.json();
                await this.loadFilterOptions();
                return;
            }
            const endpoint = this.view === 'missions' ? '/cases' : '/lego/registry';
            const res = await Auth.fetch(endpoint);
            const data = await res.json();
            if (this.view === 'missions') {
                State.testCases = data;
            }
            else State.registry = data;
        } catch (e) {
            console.error('[CaseArchive.list] Error:', e);
            UI.toast('Failed to load library data', 'error');
        }
    },
    render() {
        const container = document.getElementById(this.containerIdForView());
        if (!container) return;
        if (this.view === 'missions') this.renderTestCasesTable(container);
        else if (this.view === 'batch') this.renderBatchPlanner(container);
        else this.renderCraftSpace(container);
    },

    renderTestCasesTable(container) {
        // Check if we're doing an initial render or updating existing content
        const isInitialRender = !container.querySelector('#case-table-body');

        let filtered = (State.testCases || []).filter(i => {
            const matchSearch = (i.name || "").toLowerCase().includes(this.filters.search.toLowerCase());
            const matchProject = !this.filters.project || i.group_name === this.filters.project;
            const matchTag = !this.filters.tag || (i.tags && i.tags.includes(this.filters.tag));
            return matchSearch && matchProject && matchTag;
        });

        const total = filtered.length;
        const totalPages = Math.ceil(total / this.pageSize) || 1;

        // Ensure page is within valid range
        if (this.page > totalPages) this.page = totalPages;
        if (this.page < 1) this.page = 1;

        const start = (this.page - 1) * this.pageSize;
        const paginated = filtered.slice(start, start + this.pageSize);

        // Create table body content
        const tableRows = paginated.length ? paginated.map(c => `
            <tr class="${c.is_disabled ? 'status-disabled' : ''}">
                <td><div style="font-weight:700">${c.name}</div><div style="font-size:11px; opacity:0.6">${c.url}</div></td>
                <td><span class="badge badge-blue">${c.group_name}</span></td>
                <td><div style="display:flex; flex-wrap:wrap; gap:4px">${(c.tags || []).map(t => `<span class="tag-badge">${t}</span>`).join('')}</div></td>
                <td>
                    <div style="display:flex; gap:6px">
                        <button class="btn btn-blue btn-xs" onclick="CaseArchive.run('${c.id}')" title="Run Now" ${c.is_disabled ? 'disabled' : ''}><i data-lucide="play"></i></button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.loadToCanvas('${c.id}')" title="Edit Logic"><i data-lucide="edit-3"></i></button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.toggleStatus('${c.id}')" title="${c.is_disabled ? 'Enable' : 'Disable'}"><i data-lucide="${c.is_disabled ? 'eye' : 'eye-off'}"></i></button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.viewReports('${c.id}')" title="Execution Reports"><i data-lucide="file-text"></i></button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.viewHistory('${c.id}')" title="Audit History"><i data-lucide="history"></i></button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.editTags('${c.id}')" title="Tags"><i data-lucide="tag"></i></button>
                        <button class="btn btn-outline btn-xs btn-danger" onclick="CaseArchive.deleteCase('${c.id}')" title="Delete"><i data-lucide="trash-2"></i></button>
                    </div>
                </td>
            </tr>`).join('') : '<tr><td colspan="4" style="text-align:center; padding:40px; color:var(--text-muted)">No test cases yet.</td></tr>';

        if (isInitialRender) {
            // First render - create full structure
            container.innerHTML = `
                <div class="filter-bar">
                    <div class="filter-group">
                        <input type="text" id="case-search" placeholder="Search name..." class="btn-outline btn-sm" value="${this.filters.search}">
                        <select data-project-filter class="btn-outline btn-sm" style="min-width:160px" onchange="CaseArchive.setFilter('project', this.value)"></select>
                    </div>
                    <div id="case-pagination" style="margin-left:auto"></div>
                </div>
                <div class="card" style="padding:0; overflow:hidden">
                    <table class="library-table">
                        <thead><tr><th>Test Case Name</th><th>Project</th><th>Tags</th><th style="width:180px">Actions</th></tr></thead>
                        <tbody id="case-table-body">
                            ${tableRows}
                        </tbody>
                    </table>
                </div>`;

            UI.renderPagination('case-pagination', this.page, totalPages, (p) => {
                this.page = p;
                this.renderTestCasesTable(container);
            }, this.pageSize, (s) => {
                this.pageSize = s;
                this.page = 1;
                this.renderTestCasesTable(container);
            }, total);

            // Add input listener after initial render
            const searchInput = container.querySelector('#case-search');
            if (searchInput) {
                searchInput.addEventListener('input', (e) => {
                    this.filters.search = e.target.value;
                    this.page = 1;
                    const stateToSave = {
                        filters: { ...this.filters },
                        view: this.view,
                        page: this.page
                    };
                    localStorage.setItem('caseArchive_filters', JSON.stringify(stateToSave));
                    this.renderTestCasesTable(container);
                });
            }
        } else {
            // Update only the table body and pagination
            const tableBody = container.querySelector('#case-table-body');
            if (tableBody) {
                tableBody.innerHTML = tableRows;
            }
            
            UI.renderPagination('case-pagination', this.page, totalPages, (p) => {
                this.page = p;
                this.renderTestCasesTable(container);
            }, this.pageSize, (s) => {
                this.pageSize = s;
                this.page = 1;
                this.renderTestCasesTable(container);
            }, total);
        }
        this.loadFilterOptions();
        lucide.createIcons({ props: { query: `#${container.id}` } });
    },

    renderBatchPlanner(container) {
        const rows = State.batchTargets || [];
        const analyzingCount = rows.filter(t => t.status === 'New' && !(t.test_steps || []).length && !t.failure_reason).length;
        if (analyzingCount && State.batchAnalyzingToastCount !== analyzingCount) {
            UI.toast(`AI is generating strategy for ${analyzingCount} batch target${analyzingCount > 1 ? 's' : ''}.`, 'info');
            State.batchAnalyzingToastCount = analyzingCount;
        } else if (!analyzingCount) {
            State.batchAnalyzingToastCount = 0;
        }
        const filtered = rows.filter(t => {
            const search = (this.filters.search || '').toLowerCase();
            const matchSearch = !search || [t.title, t.content, t.project, t.reviewer, t.status].some(v => String(v || '').toLowerCase().includes(search));
            const matchProject = !this.filters.project || t.project === this.filters.project;
            const matchStatus = !this.filters.status || t.status === this.filters.status;
            const reviewerValue = t.reviewer || '';
            const matchReviewer = !this.filters.reviewer || reviewerValue === this.filters.reviewer;
            return matchSearch && matchProject && matchStatus && matchReviewer;
        });
        const total = filtered.length;
        const totalPages = Math.ceil(total / this.pageSize) || 1;
        if (this.page > totalPages) this.page = totalPages;
        const start = (this.page - 1) * this.pageSize;
        const pageData = filtered.slice(start, start + this.pageSize);
        const selectedCount = State.batchSelectedCaseIds.size;
        const pageIds = pageData.map(t => t.id);
        const allPageSelected = pageIds.length > 0 && pageIds.every(id => State.batchSelectedCaseIds.has(id));
        const somePageSelected = pageIds.some(id => State.batchSelectedCaseIds.has(id));
        const statusOptions = ['', 'New', 'Pending', 'Approved', 'Denied'].map(status =>
            `<option value="${status}" ${this.filters.status === status ? 'selected' : ''}>${status || 'All Statuses'}</option>`
        ).join('');
        const reviewers = Array.from(new Set(rows.map(t => t.reviewer || '').filter(Boolean))).sort();
        const reviewerOptions = '<option value="">All Reviewers</option>' + reviewers.map(reviewer =>
            `<option value="${UI.escapeHTML(reviewer)}" ${this.filters.reviewer === reviewer ? 'selected' : ''}>${UI.escapeHTML(reviewer)}</option>`
        ).join('');
        const statusColor = (status) => ({
            New: '#2563eb',
            Pending: '#d97706',
            Approved: '#059669',
            Denied: '#dc2626'
        }[status] || '#475569');
        const stepStatus = (steps) => {
            if (!steps || !steps.length) return '<span style="color:var(--text-muted); display:inline-flex; align-items:center; gap:6px"><span class="spinner" style="width:12px; height:12px; border-width:2px"></span>AI analyzing...</span>';
            return `<span class="badge" style="background:#ecfdf5; color:#047857">${steps.length} steps</span>`;
        };
        const tableRows = pageData.length ? pageData.map(t => `
            <tr>
                <td style="width:36px"><input class="batch-row-select" type="checkbox" ${State.batchSelectedCaseIds.has(t.id) ? 'checked' : ''} onchange="CaseArchive.toggleBatchCase(${t.id}, this.checked)"></td>
                <td style="max-width:220px"><div class="table-truncate"><strong>${UI.escapeHTML(t.title || '')}</strong></div>${t.failure_reason ? `<div style="font-size:11px; color:var(--danger); margin-top:4px">${UI.escapeHTML(t.failure_reason)}</div>` : ''}</td>
                <td><div class="table-truncate" title="${UI.escapeHTML(t.content || '')}">${UI.escapeHTML(t.content || '')}</div></td>
                <td style="width:110px">${stepStatus(t.test_steps || [])}</td>
                <td style="width:110px"><span class="badge badge-blue">${UI.escapeHTML(t.project || '')}</span></td>
                <td style="width:110px">${UI.escapeHTML(t.reviewer || '-')}</td>
                <td style="width:100px"><span class="badge" style="background:${statusColor(t.status)}20; color:${statusColor(t.status)}">${UI.escapeHTML(t.status)}</span></td>
                <td style="width:136px"><div style="display:flex; gap:6px; flex-wrap:nowrap; align-items:center">
                    <button class="btn btn-outline btn-xs btn-icon-only" onclick="CaseArchive.executeBatchTarget(${t.id})" title="Run"><i data-lucide="play"></i></button>
                    <button class="btn btn-outline btn-xs" onclick="CaseArchive.reviewBatchTarget(${t.id})" title="Review"><i data-lucide="clipboard-check"></i></button>
                    <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${t.id})" title="Regenerate"><i data-lucide="refresh-cw"></i></button>
                    <button class="btn btn-red-outline btn-xs" onclick="CaseArchive.deleteBatchTarget(${t.id})" title="Delete"><i data-lucide="trash-2"></i></button>
                </div></td>
            </tr>`).join('') : '<tr><td colspan="8" style="text-align:center; padding:40px; color:var(--text-muted)">No batch targets yet.</td></tr>';

        container.innerHTML = `
            <div class="filter-bar">
                <div class="filter-group">
                    <input type="text" id="batch-search" placeholder="Search batch targets..." class="btn-outline btn-sm" value="${UI.escapeHTML(this.filters.search || '')}">
                    <select data-project-filter class="btn-outline btn-sm" style="min-width:160px" onchange="CaseArchive.setFilter('project', this.value)"></select>
                </div>
                <button class="btn btn-blue btn-sm" onclick="CaseArchive.openBatchNewModal()"><i data-lucide="plus"></i> New</button>
                <button class="btn btn-outline btn-sm" onclick="CaseArchive.toggleBatchFilters()"><i data-lucide="filter"></i> Filters</button>
                <button class="btn btn-outline btn-sm" onclick="CaseArchive.refreshBatchTargets()"><i data-lucide="refresh-cw"></i> Refresh</button>
                <button id="batch-run-selected" class="btn btn-outline btn-sm" onclick="CaseArchive.executeSelectedBatchCases()" ${selectedCount ? '' : 'disabled'}><i data-lucide="play"></i> Run</button>
                <button id="batch-delete-selected" class="btn btn-red-outline btn-sm" onclick="CaseArchive.deleteSelectedBatchTargets()" ${selectedCount ? '' : 'disabled'}><i data-lucide="trash-2"></i> Delete</button>
                <div id="batch-pagination" style="margin-left:auto"></div>
            </div>
            <div id="batch-filter-panel" class="filter-bar" style="${this.batchFiltersOpen ? '' : 'display:none'}; margin-top:-4px">
                <div class="filter-group">
                    <select id="batch-status-filter" class="btn-outline btn-sm" onchange="CaseArchive.setFilter('status', this.value)">${statusOptions}</select>
                    <select id="batch-reviewer-filter" class="btn-outline btn-sm" onchange="CaseArchive.setFilter('reviewer', this.value)">${reviewerOptions}</select>
                    <button class="btn btn-outline btn-sm" onclick="CaseArchive.clearBatchFilters()">Reset</button>
                </div>
            </div>
            <div class="card" style="padding:0; overflow:hidden">
                <table class="library-table">
                    <thead><tr><th style="width:36px"><input id="batch-select-page" type="checkbox" ${allPageSelected ? 'checked' : ''} onchange="CaseArchive.toggleBatchPageSelection(${JSON.stringify(pageIds)}, this.checked)"></th><th>Title</th><th>Content</th><th style="width:110px">Test Steps</th><th style="width:110px">Project</th><th style="width:110px">Reviewer</th><th style="width:100px">Status</th><th style="width:136px">Actions</th></tr></thead>
                    <tbody>${tableRows}</tbody>
                </table>
            </div>`;
        UI.renderPagination('batch-pagination', this.page, totalPages, (p) => {
            this.page = p;
            this.renderBatchPlanner(container);
        }, this.pageSize, (s) => {
            this.pageSize = s;
            this.page = 1;
            this.renderBatchPlanner(container);
        }, total);
        const searchInput = document.getElementById('batch-search');
        if (searchInput) searchInput.oninput = e => {
            this.filters.search = e.target.value;
            this.page = 1;
            this.saveArchiveState();
            this.renderBatchPlanner(container);
        };
        const selectPage = document.getElementById('batch-select-page');
        if (selectPage) selectPage.indeterminate = !allPageSelected && somePageSelected;
        this.loadFilterOptions();
        this.updateBatchPolling();
        lucide.createIcons({ props: { query: `#${container.id}` } });
    },

    toggleBatchFilters() {
        this.batchFiltersOpen = !this.batchFiltersOpen;
        this.render();
    },

    clearBatchFilters() {
        this.filters.status = '';
        this.filters.reviewer = '';
        this.page = 1;
        this.saveArchiveState();
        this.render();
    },

    hasActiveBatchGeneration() {
        return (State.batchTargets || []).some(t => t.status === 'New' && !(t.test_steps || []).length && !t.failure_reason);
    },

    updateBatchPolling() {
        if (this.view === 'batch' && this.hasActiveBatchGeneration()) this.startBatchPolling();
        else this.stopBatchPolling();
    },

    startBatchPolling() {
        if (State.batchPoller) return;
        State.batchPoller = setInterval(async () => {
            if (this.view !== 'batch') {
                this.stopBatchPolling();
                return;
            }
            await this.list();
            this.render();
        }, 3000);
    },

    stopBatchPolling() {
        if (State.batchPoller) {
            clearInterval(State.batchPoller);
            State.batchPoller = null;
        }
    },

    toggleBatchCase(id, checked) {
        if (checked) State.batchSelectedCaseIds.add(id);
        else State.batchSelectedCaseIds.delete(id);
        this.updateBatchToolbarState();
    },

    toggleBatchPageSelection(ids, checked) {
        (ids || []).forEach(id => {
            if (checked) State.batchSelectedCaseIds.add(id);
            else State.batchSelectedCaseIds.delete(id);
        });
        this.render();
    },

    updateBatchToolbarState() {
        const hasSelection = State.batchSelectedCaseIds.size > 0;
        const runBtn = document.getElementById('batch-run-selected');
        const deleteBtn = document.getElementById('batch-delete-selected');
        if (runBtn) runBtn.disabled = !hasSelection;
        if (deleteBtn) deleteBtn.disabled = !hasSelection;
        const rowChecks = Array.from(document.querySelectorAll('.batch-row-select'));
        const selectPage = document.getElementById('batch-select-page');
        if (selectPage && rowChecks.length) {
            const checkedCount = rowChecks.filter(cb => cb.checked).length;
            selectPage.checked = checkedCount === rowChecks.length;
            selectPage.indeterminate = checkedCount > 0 && checkedCount < rowChecks.length;
        }
    },

    async refreshBatchTargets() {
        await this.list();
        this.render();
    },

    async openBatchNewModal() {
        const projects = await (await Auth.fetch('/projects')).json();
        const projectOptions = projects.map(p => `<option value="${p.id}">${UI.escapeHTML(p.name)}</option>`).join('');
        UI.modal(`
            <div style="width:640px">
                <h3 style="margin-top:0">New Batch Target</h3>
                <div class="form-group">
                    <label>Project</label>
                    <select id="batch-new-project" style="width:100%">${projectOptions}</select>
                </div>
                <div class="form-group">
                    <label>Input Method</label>
                    <div class="platform-toggle">
                        <label class="toggle-option">
                            <input type="radio" name="batchNewMode" value="content" checked onchange="CaseArchive.updateBatchNewMode()">
                            <span>Manual Content</span>
                        </label>
                        <label class="toggle-option">
                            <input type="radio" name="batchNewMode" value="file" onchange="CaseArchive.updateBatchNewMode()">
                            <span>Import File</span>
                        </label>
                    </div>
                </div>
                <div id="batch-new-content-panel" class="form-group">
                    <label>Test Target Content</label>
                    <textarea id="batch-new-content" placeholder="Paste one or more test goals. Use one line per target." style="width:100%; min-height:180px"></textarea>
                </div>
                <div id="batch-new-file-panel" class="form-group" style="display:none">
                    <label>Import File</label>
                    <select id="batch-new-source-type" style="width:100%; margin-bottom:8px">
                        <option value="oriole" selected>Oriole</option>
                        <option value="mantis">Mantis</option>
                        <option value="cs_ticket">CS Ticket</option>
                        <option value="docs">Docs</option>
                    </select>
                    <input id="batch-new-file" type="file" style="width:100%">
                </div>
                <div style="display:flex; justify-content:flex-end; gap:8px; margin-top:20px">
                    <button class="btn btn-outline" onclick="UI.closeModal()">Cancel</button>
                    <button class="btn btn-blue" onclick="CaseArchive.submitBatchNewModal()"><i data-lucide="plus"></i> Create</button>
                </div>
            </div>`);
        this.updateBatchNewMode();
        lucide.createIcons({ props: { query: '#active-modal-overlay' } });
    },

    updateBatchNewMode() {
        const mode = document.querySelector('input[name="batchNewMode"]:checked')?.value || 'content';
        const contentPanel = document.getElementById('batch-new-content-panel');
        const filePanel = document.getElementById('batch-new-file-panel');
        const contentInput = document.getElementById('batch-new-content');
        const fileInput = document.getElementById('batch-new-file');
        const sourceType = document.getElementById('batch-new-source-type');
        const isContent = mode === 'content';
        if (contentPanel) contentPanel.style.display = isContent ? 'block' : 'none';
        if (filePanel) filePanel.style.display = isContent ? 'none' : 'block';
        if (contentInput) {
            contentInput.disabled = !isContent;
            if (!isContent) contentInput.value = '';
        }
        if (fileInput) {
            fileInput.disabled = isContent;
            if (isContent) fileInput.value = '';
        }
        if (sourceType) sourceType.disabled = isContent;
    },

    async submitBatchNewModal() {
            const groupId = document.getElementById('batch-new-project')?.value;
            const mode = document.querySelector('input[name="batchNewMode"]:checked')?.value || 'content';
            const fileInput = document.getElementById('batch-new-file');
            const file = mode === 'file' ? fileInput?.files?.[0] : null;
            const contentLines = mode === 'content'
                ? String(document.getElementById('batch-new-content')?.value || '').split('\n').map(v => v.trim()).filter(Boolean)
                : [];
            if (mode === 'file' && !file) { UI.toast('Choose an import file', 'warning'); return; }
            if (mode === 'content' && !contentLines.length) { UI.toast('Enter target content', 'warning'); return; }

            if (file) {
                const formData = new FormData();
                formData.append('file', file);
                formData.append('group_id', groupId);
                formData.append('source_type', document.getElementById('batch-new-source-type')?.value || 'oriole');
                await Auth.fetch('/test-cases/batch/generate', { method: 'POST', body: formData });
            } else {
                for (const line of contentLines) {
                    await Auth.fetch('/test-cases/batch/targets', {
                        method: 'POST',
                        body: JSON.stringify({
                            group_id: parseInt(groupId),
                            content: line,
                            source_type: document.getElementById('batch-new-source-type')?.value || 'manual'
                        })
                    });
                }
            }
            UI.toast('Batch target job created', 'success');
            UI.closeModal();
            await this.list();
            this.render();
            this.startBatchPolling();
    },

    async reviewBatchTarget(id) {
        const target = (State.batchTargets || []).find(t => t.id === id);
        if (!target) return;
        await this.updateBatchStatus(id, 'Pending', false);
        const fresh = (State.batchTargets || []).find(t => t.id === id) || target;
        const stepsText = (fresh.test_steps || []).map((s, i) => `${i + 1}. ${s.description || s.goal || ''}`).join('\n');
        const stepEvidenceHtml = (fresh.test_steps || []).length
            ? (fresh.test_steps || []).map((s, i) => {
                const refs = (s.source_refs || []).map(r => `<span class="badge" style="background:#eef2ff; color:#3730a3">${UI.escapeHTML(r)}</span>`).join(' ');
                const assumptions = (s.assumptions || []).map(a => `<div style="color:#92400e">${UI.escapeHTML(a)}</div>`).join('');
                const confidence = s.confidence === undefined || s.confidence === null ? '-' : `${Math.round(Number(s.confidence) * 100)}%`;
                return `<div style="padding:8px 0; border-bottom:1px solid var(--border)">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:10px">
                        <div style="font-size:12px; font-weight:800">Step ${i + 1}</div>
                        <div style="font-size:12px; color:var(--text-secondary)">Confidence: ${UI.escapeHTML(confidence)}</div>
                    </div>
                    <div style="font-size:12px; margin-top:5px">${refs || '<span style="color:var(--text-muted)">No source refs</span>'}</div>
                    ${assumptions ? `<div style="font-size:12px; margin-top:5px">${assumptions}</div>` : ''}
                </div>`;
            }).join('')
            : '<div style="font-size:12px; color:var(--text-muted)">No step evidence available.</div>';
        const context = fresh.domain_context || {};
        const contextCount = (context.knowledge_sources || []).length + (context.similar_cases || []).length + (context.registered_blocks || []).length + (context.config_maps || []).length;
        const renderContextList = (items, formatter) => (items || []).length
            ? items.map(formatter).join('')
            : '<div style="font-size:12px; color:var(--text-muted); padding:8px 0">None found.</div>';
        const knowledgeHtml = renderContextList(context.knowledge_sources, s => `
            <div style="padding:8px 0; border-bottom:1px solid var(--border)">
                <div style="font-size:12px; font-weight:700">${UI.escapeHTML(s.ref || s.file || 'Source')}</div>
                <div style="font-size:12px; color:var(--text-secondary); line-height:1.45; margin-top:3px">${UI.escapeHTML(s.content || '')}</div>
            </div>`);
        const casesHtml = renderContextList(context.similar_cases, c => `
            <div style="padding:7px 0; border-bottom:1px solid var(--border)">
                <div style="font-size:12px; font-weight:700">${UI.escapeHTML(c.name || c.id || 'Case')}</div>
                <div style="font-size:12px; color:var(--text-secondary)">${UI.escapeHTML(c.goal || '')}</div>
            </div>`);
        const blocksHtml = renderContextList(context.registered_blocks, b => `
            <div style="padding:7px 0; border-bottom:1px solid var(--border)">
                <div style="font-size:12px; font-weight:700">${UI.escapeHTML(b.name || '')}</div>
                <div style="font-size:12px; color:var(--text-secondary)">${UI.escapeHTML([b.type, b.tags].filter(Boolean).join(' | '))}</div>
            </div>`);
        const configHtml = renderContextList(context.config_maps, m => `
            <div style="padding:7px 0; border-bottom:1px solid var(--border)">
                <div style="font-size:12px; font-weight:700">${UI.escapeHTML(m.name || m.filename || 'ConfigMap')}</div>
                <div style="font-size:12px; color:var(--text-secondary); line-height:1.45">${UI.escapeHTML(m.content || '')}</div>
            </div>`);
        const assumptionsHtml = renderContextList(context.assumptions, a => `
            <div style="font-size:12px; color:#92400e; padding:4px 0">${UI.escapeHTML(a)}</div>`);
        const content = `
            <div style="width:760px; max-height:82vh; display:flex; flex-direction:column">
                <h3 style="margin-top:0">Review Batch Target</h3>
                <div class="form-group"><label>Title</label><input id="batch-review-title" value="${UI.escapeHTML(fresh.title || '')}" style="width:100%"></div>
                <div class="form-group"><label>Content</label><textarea id="batch-review-content" style="width:100%; min-height:90px">${UI.escapeHTML(fresh.content || '')}</textarea></div>
                <div class="form-group"><label>Test Steps</label><textarea id="batch-review-steps" style="width:100%; min-height:220px">${UI.escapeHTML(stepsText)}</textarea></div>
                <details style="border:1px solid var(--border); border-radius:8px; padding:10px 12px; margin-bottom:10px">
                    <summary style="cursor:pointer; font-weight:800; font-size:13px">Step Evidence</summary>
                    <div style="margin-top:8px; max-height:180px; overflow:auto">${stepEvidenceHtml}</div>
                </details>
                <details ${contextCount ? 'open' : ''} style="border:1px solid var(--border); border-radius:8px; padding:10px 12px; overflow:auto; max-height:260px">
                    <summary style="cursor:pointer; font-weight:800; font-size:13px">Grounding Context (${contextCount})</summary>
                    <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; margin-top:10px">
                        <div><div style="font-size:12px; font-weight:800; color:var(--text-secondary)">Product Docs</div>${knowledgeHtml}</div>
                        <div><div style="font-size:12px; font-weight:800; color:var(--text-secondary)">Similar Cases</div>${casesHtml}</div>
                        <div><div style="font-size:12px; font-weight:800; color:var(--text-secondary)">Registered Blocks</div>${blocksHtml}</div>
                        <div><div style="font-size:12px; font-weight:800; color:var(--text-secondary)">ConfigMaps</div>${configHtml}</div>
                    </div>
                    <div style="margin-top:10px; padding-top:8px; border-top:1px solid var(--border)">
                        <div style="font-size:12px; font-weight:800; color:var(--text-secondary)">Assumptions / Gaps</div>
                        ${assumptionsHtml}
                    </div>
                </details>
                <div class="form-group" style="margin-top:12px">
                    <label>Regenerate With</label>
                    <div style="display:flex; gap:8px; flex-wrap:wrap">
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${id}, 'more_docs')">More Docs</button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${id}, 'similar_cases')">Similar Cases</button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${id}, 'higher_level')">Higher-Level</button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${id}, 'execution_ready')">Execution-Ready</button>
                        <button class="btn btn-outline btn-xs" onclick="CaseArchive.refreshBatchTarget(${id}, 'add_prereqs')">Add Prereqs</button>
                    </div>
                </div>
                <div style="display:flex; justify-content:flex-end; gap:8px; margin-top:16px">
                    <button class="btn btn-outline" onclick="UI.closeModal()">Close</button>
                    <button class="btn btn-red-outline" onclick="CaseArchive.saveBatchReview(${id}, 'Denied')">Deny</button>
                    <button class="btn btn-blue" onclick="CaseArchive.saveBatchReview(${id}, 'Approved')">Approve</button>
                </div>
            </div>`;
        UI.modal(content);
    },

    async saveBatchReview(id, status) {
        const steps = String(document.getElementById('batch-review-steps')?.value || '')
            .split('\n')
            .map(v => v.trim().replace(/^\d+[\.)]\s*/, ''))
            .filter(Boolean)
            .map((description, idx) => ({ step_number: idx + 1, description, step_type: 'dynamic', is_lego: false }));
        const payload = {
            title: document.getElementById('batch-review-title')?.value || '',
            content: document.getElementById('batch-review-content')?.value || '',
            test_steps: steps,
            status
        };
        await Auth.fetch(`/test-cases/batch/targets/${id}`, { method: 'PUT', body: JSON.stringify(payload) });
        UI.toast(status === 'Approved' ? 'Approved' : 'Denied', 'success');
        UI.closeModal();
        await this.list();
        this.render();
    },

    async updateBatchStatus(id, status, rerender = true) {
        await Auth.fetch(`/test-cases/batch/targets/${id}`, { method: 'PUT', body: JSON.stringify({ status }) });
        await this.list();
        if (rerender) this.render();
    },

    async refreshBatchTarget(id, mode = 'balanced') {
        await Auth.fetch(`/test-cases/batch/targets/${id}/regenerate`, {
            method: 'POST',
            body: JSON.stringify({ mode })
        });
        UI.toast('Regeneration job created', 'success');
        UI.closeModal();
        await this.list();
        this.render();
        this.startBatchPolling();
    },

    async deleteSelectedBatchTargets() {
        const ids = Array.from(State.batchSelectedCaseIds);
        if (!ids.length) return;
        UI.confirm(`Delete ${ids.length} selected batch target(s)?`, async () => {
            await Auth.fetch('/test-cases/batch/targets', { method: 'DELETE', body: JSON.stringify(ids) });
            State.batchSelectedCaseIds = new Set();
            UI.toast('Deleted', 'success');
            await this.list();
            this.render();
        });
    },

    async deleteBatchTarget(id) {
        UI.confirm('Delete this batch target?', async () => {
            await Auth.fetch('/test-cases/batch/targets', { method: 'DELETE', body: JSON.stringify([id]) });
            State.batchSelectedCaseIds.delete(id);
            UI.toast('Deleted', 'success');
            await this.list();
            this.render();
        });
    },

    async executeBatchTarget(id) {
        const previousSelection = new Set(State.batchSelectedCaseIds);
        State.batchSelectedCaseIds = new Set([id]);
        await this.executeSelectedBatchCases();
        State.batchSelectedCaseIds = previousSelection;
        this.render();
    },

    async executeSelectedBatchCases() {
        const targetIds = Array.from(State.batchSelectedCaseIds);
        if (!targetIds.length) { UI.toast('Select approved batch targets to run', 'warning'); return; }
        const selectedTargets = (State.batchTargets || []).filter(t => State.batchSelectedCaseIds.has(t.id));
        const invalidTarget = selectedTargets.find(t => t.status !== 'Approved');
        if (invalidTarget) {
            UI.toast(`Approve "${invalidTarget.title}" before running it`, 'warning');
            return;
        }
        const projectIds = Array.from(new Set(selectedTargets.map(t => t.group_id).filter(Boolean)));
        if (projectIds.length !== 1) {
            UI.toast('Select batch targets from one project for a shared run setup', 'warning');
            return;
        }

        State.batchRunMobileConfig = null;
        const groupId = projectIds[0];
        const projectName = selectedTargets[0]?.project || 'Project';
        const [credentialsRes, configMapsRes] = await Promise.all([
            Auth.fetch('/credentials'),
            Auth.fetch('/config-maps')
        ]);
        const credentials = (await credentialsRes.json()).filter(c => c.group_id == groupId);
        const configMaps = (await configMapsRes.json()).filter(m => m.group_id == groupId);
        const credentialOptions = '<option value="">-- Manual Input --</option>' + credentials.map(c => {
            const label = c.username || c.email_user || 'OTP only';
            return `<option value="${c.id}">${UI.escapeHTML(c.name)} (${UI.escapeHTML(label)})</option>`;
        }).join('');
        const configMapOptions = '<option value="">-- No Config Map --</option>' + configMaps.map(m =>
            `<option value="${m.id}">${UI.escapeHTML(m.name)} (${UI.escapeHTML(m.filename)})</option>`
        ).join('');

        UI.modal(`
            <div style="width:min(620px, calc(100vw - 40px)); max-height:86vh; overflow:auto">
                <div style="display:flex; align-items:center; justify-content:space-between; gap:16px; border-bottom:1px solid var(--border); padding-bottom:12px; margin-bottom:18px">
                    <div>
                        <h3 style="margin:0">Run Batch Targets</h3>
                        <div style="font-size:12px; color:var(--text-muted); margin-top:4px">${targetIds.length} target(s) - ${UI.escapeHTML(projectName)}</div>
                    </div>
                    <button class="btn btn-icon-only" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>

                <div class="form-group-row">
                    <label>Target Group</label>
                    <input type="text" value="${UI.escapeHTML(projectName)}" disabled style="width:100%">
                </div>
                <div class="form-group-row">
                    <label>Group Credentials</label>
                    <select id="batch-run-credential" style="width:100%">${credentialOptions}</select>
                </div>
                <div class="form-group-row">
                    <label>Config Map (Env Vars)</label>
                    <select id="batch-run-config-map" style="width:100%">${configMapOptions}</select>
                </div>
                <div class="form-group-row">
                    <label>Platform</label>
                    <div class="platform-toggle">
                        <label class="toggle-option">
                            <input type="radio" name="batchRunPlatformType" value="web" checked onchange="CaseArchive.onBatchRunPlatformChange()">
                            <span>Web (Desktop)</span>
                        </label>
                        <label class="toggle-option">
                            <input type="radio" name="batchRunPlatformType" value="mobile" onchange="CaseArchive.onBatchRunPlatformChange()">
                            <span>Mobile (Device/Cloud)</span>
                        </label>
                    </div>
                </div>
                <div class="form-group-row">
                    <label>Target URL / Deep Link</label>
                    <div style="width:100%">
                        <input id="batch-run-url" type="text" value="http://10.160.13.190" style="width:100%">
                        <button id="batch-run-mobile-summary" type="button" onclick="CaseArchive.openBatchRunMobileConfig()" style="display:none; width:100%; text-align:left; border:1px solid var(--border); background:var(--bg-main); border-radius:var(--radius-sm); padding:12px; cursor:pointer; color:var(--text-main)"></button>
                    </div>
                </div>
                <div class="form-group-row">
                    <label>Language</label>
                    <select id="batch-run-language" style="width:100%">
                        <option value="English">English</option>
                        <option value="Chinese">Chinese</option>
                    </select>
                </div>
                <div style="margin-top:18px; display:flex; flex-direction:column; gap:12px; padding:12px; background:var(--background); border-radius:var(--radius-md)">
                    <div style="display:flex; align-items:center; gap:10px">
                        <input type="checkbox" id="batch-run-uiux" checked style="width:18px; height:18px; margin:0; cursor:pointer">
                        <label for="batch-run-uiux" style="font-size:13px; font-weight:600; cursor:pointer; color:var(--text-secondary)">Enable AI UI/UX Verification (Skill)</label>
                    </div>
                </div>
                <div style="display:flex; justify-content:flex-end; gap:10px; margin-top:24px">
                    <button class="btn btn-outline" onclick="UI.closeModal()">Cancel</button>
                    <button id="batch-run-submit" class="btn btn-blue" onclick="CaseArchive.submitBatchRun(${JSON.stringify(targetIds)})"><i data-lucide="play"></i> Run</button>
                </div>
            </div>
        `);
        this.renderBatchRunMobileSummary();
        if (window.lucide) lucide.createIcons({ props: { query: '#active-modal-overlay' } });
    },

    onBatchRunPlatformChange() {
        const platformType = document.querySelector('input[name="batchRunPlatformType"]:checked')?.value || 'web';
        const urlInput = document.getElementById('batch-run-url');
        const summary = document.getElementById('batch-run-mobile-summary');
        if (!urlInput || !summary) return;
        if (platformType === 'web') {
            State.batchRunMobileConfig = null;
            urlInput.style.display = 'block';
            urlInput.disabled = false;
            if (!urlInput.value) urlInput.value = 'http://10.160.13.190';
            summary.style.display = 'none';
            return;
        }
        urlInput.style.display = 'none';
        summary.style.display = 'block';
        this.renderBatchRunMobileSummary();
        if (!State.batchRunMobileConfig) this.openBatchRunMobileConfig();
    },

    renderBatchRunMobileSummary() {
        const summary = document.getElementById('batch-run-mobile-summary');
        if (!summary) return;
        const config = State.batchRunMobileConfig;
        if (!config) {
            summary.innerHTML = `
                <div style="display:flex; align-items:center; justify-content:space-between; gap:12px">
                    <div>
                        <div style="font-weight:800; font-size:13px">Mobile configuration required</div>
                        <div style="font-size:12px; color:var(--text-muted); margin-top:3px">Select a device or cloud target and application.</div>
                    </div>
                    <span class="badge badge-blue">Configure</span>
                </div>`;
            return;
        }
        const provider = config.provider === 'gads' ? 'Real Device (GADS)' : 'Cloud Emulator';
        summary.innerHTML = `
            <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:12px">
                <div style="min-width:0">
                    <div style="font-weight:800; font-size:13px; margin-bottom:4px">${provider}</div>
                    <div style="font-size:12px; color:var(--text-secondary); line-height:1.55">
                        <div><strong>Device:</strong> ${UI.escapeHTML(config.device_label || config.device_id || '')}</div>
                        <div><strong>Platform:</strong> ${UI.escapeHTML(String(config.platform || '').toUpperCase())}</div>
                        <div><strong>App:</strong> <span style="font-family:var(--font-mono); font-size:11px">${UI.escapeHTML(config.app_label || config.app || '')}</span></div>
                        <div><strong>Appium:</strong> <span style="font-family:var(--font-mono); font-size:11px">${UI.escapeHTML(config.server_url || config.appium_url || '')}</span></div>
                    </div>
                </div>
                <span class="badge badge-blue" style="white-space:nowrap">Modify</span>
            </div>`;
    },

    async openBatchRunMobileConfig() {
        UI.toast('Fetching available mobile devices...', 'info', 'batch_fetch_devices');
        try {
            const [devicesRes, appsRes] = await Promise.all([
                Auth.fetch('/mobile/available-devices'),
                Auth.fetch('/mobile/apps')
            ]);
            State.batchRunDevices = await devicesRes.json();
            const appsBody = await appsRes.json();
            State.batchRunApps = appsBody.items || [];
            UI.toast(`Found ${State.batchRunDevices.length} mobile devices`, 'success', 'batch_fetch_devices');
        } catch (e) {
            UI.toast('Error loading mobile devices', 'error');
            return;
        }
        const existing = State.batchRunMobileConfig || {};
        const existingOverlay = document.getElementById('batch-run-mobile-overlay');
        if (existingOverlay) existingOverlay.remove();
        const overlay = document.createElement('div');
        overlay.className = 'overlay';
        overlay.id = 'batch-run-mobile-overlay';
        overlay.innerHTML = `<div class="card" style="position:relative">
            <div id="batch-run-mobile-modal" style="width:min(460px, calc(100vw - 40px))">
                <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:12px">Mobile Mission Setup</h3>
                <div class="form-group" style="margin-bottom:20px">
                    <label style="font-weight:700; color:var(--text-secondary); margin-bottom:10px; display:block">Resource Type</label>
                    <div class="platform-toggle">
                        <label class="toggle-option">
                            <input type="radio" name="batchRunMobileProvider" value="emulator_cloud" ${existing.provider !== 'gads' ? 'checked' : ''} onchange="CaseArchive.updateBatchRunDeviceList()">
                            <span>Cloud Emulator</span>
                        </label>
                        <label class="toggle-option">
                            <input type="radio" name="batchRunMobileProvider" value="gads" ${existing.provider === 'gads' ? 'checked' : ''} onchange="CaseArchive.updateBatchRunDeviceList()">
                            <span>Real Device (GADS)</span>
                        </label>
                    </div>
                </div>
                <div class="form-group" style="margin-bottom:16px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Device</label>
                    <select id="batch-run-mobile-device" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="CaseArchive.updateBatchRunAppList()">
                        <option value="">-- Select Device --</option>
                    </select>
                </div>
                <div class="form-group" style="margin-bottom:24px">
                    <label style="font-weight:700; color:var(--text-secondary)">Target Application</label>
                    <select id="batch-run-mobile-app" style="width:100%; padding:8px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--bg-main); color:var(--text-main); margin-top:4px" onchange="CaseArchive.onBatchRunAppChange()">
                        <option value="">-- Select Application --</option>
                        <option value="custom">-- Other (Enter Custom ID) --</option>
                    </select>
                    <input type="text" id="batch-run-mobile-package" placeholder="e.g. com.fortinet.ftm" style="width:100%; padding:8px; margin-top:8px; display:none">
                </div>
                <div class="flex-row" style="justify-content:flex-end; gap:12px">
                    <button class="btn btn-outline" onclick="CaseArchive.cancelBatchRunMobileConfig()">Cancel</button>
                    <button class="btn btn-blue" onclick="CaseArchive.submitBatchRunMobileConfig()">Save Configuration</button>
                </div>
            </div>
        </div>`;
        document.body.appendChild(overlay);
        overlay.onclick = (e) => { if (e.target === overlay) CaseArchive.cancelBatchRunMobileConfig(); };
        this.updateBatchRunDeviceList();
        if (existing.device_id) {
            const devSel = document.getElementById('batch-run-mobile-device');
            if (devSel) {
                devSel.value = existing.device_id;
                this.updateBatchRunAppList();
            }
            const appSel = document.getElementById('batch-run-mobile-app');
            const customInput = document.getElementById('batch-run-mobile-package');
            const hasApp = (State.batchRunApps || []).some(a => a.package_id === existing.app);
            if (appSel && existing.app) {
                appSel.value = hasApp ? existing.app : 'custom';
                this.onBatchRunAppChange();
                if (!hasApp && customInput) customInput.value = existing.app;
            }
        }
    },

    updateBatchRunDeviceList() {
        const provider = document.querySelector('input[name="batchRunMobileProvider"]:checked')?.value || 'emulator_cloud';
        const select = document.getElementById('batch-run-mobile-device');
        if (!select) return;
        const devices = (State.batchRunDevices || []).filter(d => d.provider === provider);
        select.innerHTML = devices.length
            ? '<option value="">-- Select Device --</option>' + devices.map(d => `<option value="${UI.escapeHTML(d.id)}">${UI.escapeHTML(d.name)} (${UI.escapeHTML(d.version)}) [${UI.escapeHTML(String(d.platform).toUpperCase())}]</option>`).join('')
            : '<option value="">No devices available for this type</option>';
        this.updateBatchRunAppList();
    },

    updateBatchRunAppList() {
        const devSelect = document.getElementById('batch-run-mobile-device');
        const appSelect = document.getElementById('batch-run-mobile-app');
        if (!devSelect || !appSelect) return;
        const device = (State.batchRunDevices || []).find(d => d.id === devSelect.value);
        if (!device) {
            appSelect.innerHTML = '<option value="">-- Select Device First --</option>';
            this.onBatchRunAppChange();
            return;
        }
        const apps = (State.batchRunApps || []).filter(a => a.platform === device.platform);
        appSelect.innerHTML = '<option value="">-- Select Application --</option>' +
            apps.map(a => `<option value="${UI.escapeHTML(a.package_id)}">${UI.escapeHTML(a.name)} (${UI.escapeHTML(a.package_id)})</option>`).join('') +
            '<option value="custom">-- Other (Enter Custom ID) --</option>';
        this.onBatchRunAppChange();
    },

    onBatchRunAppChange() {
        const select = document.getElementById('batch-run-mobile-app');
        const input = document.getElementById('batch-run-mobile-package');
        if (!select || !input) return;
        input.style.display = select.value === 'custom' ? 'block' : 'none';
        if (select.value !== 'custom') input.value = select.value;
    },

    cancelBatchRunMobileConfig() {
        const overlay = document.getElementById('batch-run-mobile-overlay');
        if (overlay) overlay.remove();
        if (!State.batchRunMobileConfig) {
            const webRadio = document.querySelector('input[name="batchRunPlatformType"][value="web"]');
            if (webRadio) webRadio.checked = true;
            const urlInput = document.getElementById('batch-run-url');
            const summary = document.getElementById('batch-run-mobile-summary');
            if (urlInput) urlInput.style.display = 'block';
            if (summary) summary.style.display = 'none';
        }
        this.renderBatchRunMobileSummary();
    },

    submitBatchRunMobileConfig() {
        const provider = document.querySelector('input[name="batchRunMobileProvider"]:checked')?.value || 'emulator_cloud';
        const deviceId = document.getElementById('batch-run-mobile-device')?.value;
        const appSelect = document.getElementById('batch-run-mobile-app');
        const customInput = document.getElementById('batch-run-mobile-package');
        if (!deviceId) { UI.toast('Please select a target device', 'warning'); return; }
        const appPackage = appSelect?.value === 'custom' ? customInput?.value : appSelect?.value;
        if (!appPackage) { UI.toast('Please select an app or enter a package id', 'warning'); return; }
        const device = (State.batchRunDevices || []).find(d => d.id === deviceId);
        const app = (State.batchRunApps || []).find(a => a.package_id === appPackage);
        State.batchRunMobileConfig = {
            device_id: deviceId,
            udid: device?.udid || deviceId,
            appium_url: device?.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            server_url: device?.appium_url || (provider === 'gads' ? 'https://devicehub.qa.fortinet-us.com/grid' : ''),
            app: appPackage,
            provider,
            platform: device?.platform || 'android',
            device_label: device ? `${device.name} (${device.version})` : deviceId,
            app_label: app ? `${app.name} (${app.package_id})` : appPackage,
            capabilities: {
                "platformName": device?.platform === 'ios' ? "iOS" : "Android",
                "appium:udid": deviceId,
                "appium:app": appPackage,
                "appium:automationName": device?.platform === 'ios' ? "XCUITest" : "UiAutomator2"
            }
        };
        const overlay = document.getElementById('batch-run-mobile-overlay');
        if (overlay) overlay.remove();
        this.renderBatchRunMobileSummary();
        UI.toast('Mobile platform configured successfully', 'success');
    },

    async submitBatchRun(targetIds) {
        const submit = document.getElementById('batch-run-submit');
        const platformType = document.querySelector('input[name="batchRunPlatformType"]:checked')?.value || 'web';
        const credentialVal = document.getElementById('batch-run-credential')?.value;
        const configMapVal = document.getElementById('batch-run-config-map')?.value;
        const language = document.getElementById('batch-run-language')?.value || 'English';
        const enableUiux = !!document.getElementById('batch-run-uiux')?.checked;
        const url = document.getElementById('batch-run-url')?.value || '';
        let platform = 'web';
        let platformConfig = null;
        let finalUrl = url;

        if (platformType === 'web') {
            if (!url || !url.startsWith('http')) {
                UI.toast('Please provide a valid URL', 'warning');
                return;
            }
        } else {
            if (!State.batchRunMobileConfig) {
                UI.toast('Mobile platform not configured', 'warning');
                return;
            }
            platform = State.batchRunMobileConfig.provider === 'emulator_cloud'
                ? 'android_emulator'
                : (State.batchRunMobileConfig.platform === 'ios' ? 'ios_real' : 'android_real');
            platformConfig = JSON.stringify(State.batchRunMobileConfig);
            finalUrl = null;
        }

        try {
            if (submit) {
                submit.disabled = true;
                submit.innerHTML = '<i data-lucide="loader-2" class="spin"></i> Dispatching...';
                if (window.lucide) lucide.createIcons({ props: { query: '#batch-run-submit' } });
            }
            const res = await Auth.fetch('/test-cases/batch/execute', {
                method: 'POST',
                body: JSON.stringify({
                    target_ids: targetIds,
                    url: finalUrl,
                    credential_id: credentialVal ? parseInt(credentialVal) : null,
                    config_map_id: configMapVal ? parseInt(configMapVal) : null,
                    platform,
                    platform_config: platformConfig,
                    enable_uiux: enableUiux,
                    language
                })
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Failed to dispatch batch runs');
            UI.closeModal();
            UI.toast(`${data.run_ids.length} runs dispatched`, 'success');
            CaseArchive.switchTab('tab-test-runs');
            TestRunsTab.load();
        } catch (e) {
            UI.toast(e.message || 'Failed to dispatch batch runs', 'error');
            if (submit) {
                submit.disabled = false;
                submit.innerHTML = '<i data-lucide="play"></i> Run';
                if (window.lucide) lucide.createIcons({ props: { query: '#batch-run-submit' } });
            }
        }
    },

    renderCraftSpace(container) {
        container.innerHTML = `
            <div class="workshop-layout" style="height: calc(100vh - 180px)">
                <!-- Column 1: Left Browser -->
                <aside class="component-browser">
                    <div class="browser-tabs" style="margin-top: 16px">
                        <div class="browser-tab ${State.browserTab==='test'?'active':''}" onclick="window.CaseArchive.setBrowserTab('test')">Test</div>
                        <div class="browser-tab ${State.browserTab==='tool'?'active':''}" onclick="window.CaseArchive.setBrowserTab('tool')">Tool</div>
                        <div class="browser-tab ${State.browserTab==='cred'?'active':''}" onclick="window.CaseArchive.setBrowserTab('cred')">Cred</div>
                    </div>
                    <div class="browser-search" style="display:grid; grid-template-columns:minmax(0, 1fr) 96px; gap:6px; align-items:center">
                        <input type="text" id="browser-search-input" placeholder="Search..." oninput="window.CaseArchive.renderRegistryList(this.value)" style="width:100%; min-width:0">
                        <select data-project-filter class="btn-outline btn-sm" title="Project" style="width:96px; min-width:0; padding-left:6px; padding-right:18px" onchange="CaseArchive.setFilter('project', this.value)"></select>
                    </div>
                    <div id="registry-list" class="component-list"></div>
                </aside>

                <!-- Column 2: Middle Canvas -->
                <main class="assembly-workspace">
                    <div class="assembly-header">
                        <div class="header-title-box"><h2>Assembly Canvas</h2></div>
                        <div class="assembly-actions">
                            <button class="btn btn-outline btn-sm" onclick="window.CaseArchive.clearCanvas()">Clear</button>
                            <button class="btn btn-outline btn-sm" onclick="window.CaseArchive.previewCode()"><i data-lucide="code"></i> Preview Code</button>
                            <button class="btn btn-blue btn-sm" onclick="window.CaseArchive.saveCanvas()"><i data-lucide="save"></i> Save to Library</button>
                        </div>
                    </div>
                    <div id="skills-area" class="active-skills-bar">
                         ${State.activeSkills.length ? State.activeSkills.map(s => `<div class="skill-chip active"><i data-lucide="zap"></i> ${s}</div>`).join('') : '<span style="font-size:12px; color:var(--text-muted)">No active agentic skills. Add from Tool tab.</span>'}
                    </div>
                    <div class="canvas-main-wrapper" style="display: flex; flex: 1; overflow: hidden;">
                        <div id="composed-canvas" class="assembly-line" style="flex:1; overflow-y:auto; padding:20px;">
                            <!-- Steps rendered here -->
                        </div>
                        <aside id="flow-overview" class="flow-overview-panel">
                            <!-- Flow summary here -->
                        </aside>
                    </div>
                </main>

                <!-- Column 3: Right AI Builder -->
                <aside class="ai-builder-panel">
                    <div class="ai-builder-header">
                        <h3><i data-lucide="sparkles" style="color:var(--primary)"></i> AI Test Builder</h3>
                        <button class="btn btn-outline btn-xs" onclick="window.CaseArchive.clearAIChat()" title="Clear Session"><i data-lucide="trash-2"></i></button>
                    </div>
                    <div id="ai-chat-history" class="ai-builder-chat">
                        <div class="chat-bubble ai">Hello! I can help you assemble test flows. Describe what you want to achieve, and I'll generate the steps for you.</div>
                    </div>
                    <div class="ai-builder-input-area">
                        <div class="ai-input-container">
                            <textarea id="ai-architect-input" placeholder="e.g. Build a login flow for FIC..." onkeydown="if(event.key==='Enter'&&!event.shiftKey){event.preventDefault(); window.CaseArchive.askAI();}"></textarea>
                            <button class="ai-send-btn" onclick="window.CaseArchive.askAI()"><i data-lucide="send"></i></button>
                        </div>
                    </div>
                </aside>
            </div>`;
        
        this.renderRegistryList();
        this.renderComposedCanvas();
        this.loadFilterOptions();
        
        // Restore chat bubbles if any
        if (State.aiChatHistory.length > 0) {
            const hist = document.getElementById('ai-chat-history');
            if (hist) {
                hist.innerHTML = ''; 
                State.aiChatHistory.forEach(msg => {
                    const div = document.createElement('div');
                    div.className = `chat-bubble ${msg.role === 'assistant' ? 'ai' : 'user'}`;
                    div.innerText = msg.content;
                    hist.appendChild(div);
                });
                hist.scrollTop = hist.scrollHeight;
            }
        }

        lucide.createIcons();
    },

    setBrowserTab(tab) {
        State.browserTab = tab;
        const tabs = document.querySelectorAll('.browser-tab');
        tabs.forEach(t => {
            t.classList.toggle('active', t.innerText.toLowerCase() === tab);
        });
        
        if (tab === 'test') {
            // Load both registry and meta-tagged cases
            Promise.all([
                Auth.fetch('/lego/registry').then(r=>r.json()),
                Auth.fetch('/cases?meta_only=true').then(r=>r.json())
            ]).then(([registry, metaCases]) => {
                State.registry = registry;
                State.metaCases = metaCases;
                this.renderRegistryList(document.getElementById('browser-search-input')?.value || '');
            }).catch(err => {
                console.error('Failed to load blocks:', err);
                UI.toast('Failed to load logic blocks', 'error');
            });
        } else if (tab === 'cred' && !State.credentials.length) {
            Auth.fetch('/credentials').then(r=>r.json()).then(data => {
                State.credentials = data;
                this.renderRegistryList(document.getElementById('browser-search-input')?.value || '');
            });
        }
        this.renderRegistryList(document.getElementById('browser-search-input')?.value || '');
    },

    renderRegistryList(query = '') {
        const list = document.getElementById('registry-list');
        if (!list) return;
        
        let html = '';
        const q = query.toLowerCase();
        const selectedProject = this.filters.project;

        if (State.browserTab === 'test') {
            const basic = (State.registry || []).filter(b => (b.name||"").toLowerCase().includes(q)).map(b => {
                const isCode = b.source === 'code';
                return `
                <div class="comp-item ${isCode ? 'standard' : 'custom'}" onclick="CaseArchive.addBlockToCanvas('${b.name}')">
                    <div class="comp-name">
                        <i data-lucide="${isCode ? 'package' : 'database'}" style="width:12px; height:12px; margin-right:4px; color:${isCode ? 'var(--primary)' : '#f39c12'}"></i>
                        ${b.name}
                    </div>
                    <div class="comp-tags">
                        <span class="tag-badge min" style="background:${isCode ? 'rgba(0,123,255,0.1)' : 'rgba(243,156,18,0.1)'}; color:${isCode ? 'var(--primary)' : '#f39c12'}">
                            ${isCode ? 'Standard' : 'Custom'}
                        </span>
                        ${(b.tags || []).filter(t => t !== 'SYSTEM').map(t => `<span class="tag-badge min">${t}</span>`).join('')}
                    </div>
                </div>`;
            });
            
            const meta = (State.metaCases || []).filter(c => {
                const matchSearch = c.name.toLowerCase().includes(q);
                const matchProject = !selectedProject || c.group_name === selectedProject;
                return matchSearch && matchProject;
            }).map(c => `
                <div class="comp-item tool" onclick="CaseArchive.addMetaCaseToCanvas('${c.id}')">
                    <div class="comp-name"><i data-lucide="layers" style="width:12px; height:12px; margin-right:4px"></i>${c.name}</div>
                    <div class="comp-tags"><span class="tag-badge min" style="background:var(--primary); color:white">META</span></div>
                </div>`);
                
            html = [...basic, ...meta].join('');
        } else if (State.browserTab === 'tool') {
            const tools = [
                { name: 'uiux_evaluator', desc: 'AI UI/UX Verification', icon: 'eye' },
                { name: 'otp_fetcher', desc: 'Email OTP Retriever', icon: 'mail' }
            ].filter(t => t.name.includes(q) || t.desc.toLowerCase().includes(q));
            
            html = tools.map(t => `
                <div class="comp-item tool" onclick="CaseArchive.toggleSkill('${t.name}', '${t.icon}')">
                    <div class="comp-name"><i data-lucide="${t.icon}" style="width:12px; height:12px; margin-right:4px"></i>${t.name}</div>
                    <div class="comp-desc" style="font-size:11px; color:var(--text-muted)">${t.desc}</div>
                </div>`).join('');
        } else if (State.browserTab === 'cred') {
            const filtered = (State.credentials || []).filter(c => {
                const matchSearch = c.name.toLowerCase().includes(q) || String(c.username || '').toLowerCase().includes(q) || String(c.email_user || '').toLowerCase().includes(q);
                const matchProject = !selectedProject || c.group === selectedProject;
                return matchSearch && matchProject;
            });
            html = filtered.map(c => `
                <div class="comp-item cred" onclick="CaseArchive.injectCredential('${c.id}')">
                    <div class="comp-name"><i data-lucide="key" style="width:12px; height:12px; margin-right:4px"></i>${c.name}</div>
                    <div class="comp-desc" style="font-size:11px; color:var(--text-muted)">${c.username || c.email_user || 'OTP only'}</div>
                </div>`).join('');
        }
        
        list.innerHTML = html || '<div style="padding:20px; text-align:center; color:var(--text-muted); font-size:12px">No items found.</div>';
        lucide.createIcons({ props: { query: '#registry-list' } });
    },

    toggleSkill(name, icon) {
        if (!icon) {
            const existing = State.activeSkills.find(s => s.name === name);
            if (existing) icon = existing.icon;
        }
        if (State.activeSkills.find(s => s.name === name)) {
            State.activeSkills = State.activeSkills.filter(s => s.name !== name);
        } else {
            State.activeSkills.push({ name, icon });
        }
        this.renderSkillsBar();
        UI.toast(`Skill ${name} updated`, 'info');
    },

    renderSkillsBar() {
        const bar = document.getElementById('skills-area');
        if (!bar) return;
        if (!State.activeSkills.length) {
            bar.innerHTML = '<span style="font-size:12px; color:var(--text-muted)">No active agentic skills. Add from Tool tab.</span>';
            return;
        }
        bar.innerHTML = '<span style="font-size:12px; font-weight:700; color:var(--text-secondary); margin-right:8px">Active Skills:</span>' + 
            State.activeSkills.map(s => `
                <div class="skill-chip">
                    <i data-lucide="${s.icon}"></i>
                    <span>${s.name}${s.linked_email ? ` (${s.linked_email})` : ''}</span>
                    <i data-lucide="x" class="remove-skill" onclick="CaseArchive.toggleSkill('${s.name}')"></i>
                </div>
            `).join('');
        lucide.createIcons({ props: { query: '#skills-area' } });
    },

    injectCredential(id) {
        const cred = State.credentials.find(c => c.id == id);
        if (!cred) return;
        
        // 1. Smart Login Injection/Fill
        if (cred.username && cred.password) {
            let loginStep = State.composedSteps.find(s => s.action === 'core.web.login' || s.action.includes('login'));
            const loginParams = { username: cred.username, password: cred.password };
            
            if (loginStep) {
                loginStep.params = { ...(loginStep.params || {}), ...loginParams };
                loginStep.thought = `Auto-filled with ${cred.name}`;
                UI.toast(`Auto-filled login step with ${cred.name}`, 'success');
            } else {
                State.composedSteps.unshift({ 
                    id: Date.now()+Math.random(), 
                    action: 'core.web.login', 
                    params: loginParams, 
                    thought: `Initialize session with ${cred.name}` 
                });
                UI.toast(`Injected login step with ${cred.name}`, 'success');
            }
        }

        // 2. Automated OTP Association
        if (cred.email_user && cred.email_pass) {
            const otpSkill = { 
                name: 'otp_fetcher', 
                icon: 'mail', 
                linked_email: cred.email_user, 
                email_pass: cred.email_pass,
                pop3_server: cred.pop3_server || 'pop.gmail.com'
            };
            const existingIdx = State.activeSkills.findIndex(s => s.name === 'otp_fetcher');
            if (existingIdx !== -1) {
                State.activeSkills[existingIdx] = otpSkill;
                UI.toast(`OTP Fetcher linked to ${cred.email_user}`, 'info');
            } else {
                State.activeSkills.push(otpSkill);
                UI.toast(`OTP Skill enabled & linked to ${cred.email_user}`, 'success');
            }
        }
        this.renderComposedCanvas();
    },

    addBlockToCanvas(name) {
        State.composedSteps.push({ id: Date.now()+Math.random(), action: name, params: {}, thought: 'Manually added step' });
        this.renderComposedCanvas();
    },

    addMetaCaseToCanvas(id) {
        const c = State.metaCases.find(x => x.id === id);
        if(!c) return;
        const steps = JSON.parse(c.steps_json);
        State.composedSteps = [...State.composedSteps, ...steps.map(s => ({ ...s, id: Date.now()+Math.random() }))];
        this.renderComposedCanvas();
        UI.toast(`Imported ${steps.length} steps from ${c.name}`, 'success');
    },

    async editLogic(id) {
        const c = State.testCases.find(x => x.id === id);
        if(!c) return;
        
        State.editingCaseId = id;
        const steps = JSON.parse(c.steps_json);
        let activeTab = 'steps'; // 'steps' or 'code'
        let pythonSource = '';
        
        const history = await (await Auth.fetch(`/cases/${id}/history`)).json();

        const renderEditorUI = async () => {
            const container = document.getElementById('logic-editor-content');
            if (activeTab === 'steps') {
                container.innerHTML = `
                    <div class="assembly-line" style="background:transparent; padding:0">
                        ${steps.map((s, idx) => `
                            <div class="assembly-step">
                                <div class="step-num">${idx+1}</div>
                                <div class="step-content">
                                    <div class="step-header">
                                        <span class="step-action-name">${s.action || s.action_name || 'Dynamic Action'}</span>
                                    </div>
                                    <div class="step-params-grid">
                                        ${Object.entries(s.params || {}).map(([k,v]) => `
                                            <div class="param-input-row">
                                                <label>${k}</label>
                                                <input type="text" value="${v}" onchange="CaseArchive.updateEditorParam(${idx}, '${k}', this.value)">
                                            </div>`).join('')}
                                    </div>
                                </div>
                            </div>`).join('')}
                    </div>`;
            } else {
                if (!pythonSource) {
                    container.innerHTML = `<div class="code-preview-area"><div class="loading-spinner"></div> Loading real source...</div>`;
                    const res = await (await Auth.fetch(`/cases/${id}/source`)).json();
                    pythonSource = res.source;
                }
                container.innerHTML = `<div class="code-preview-area">${pythonSource}</div>`;
            }
        };

        const modalHtml = `
            <div class="card large-editor">
                <div class="editor-header">
                    <div style="display:flex; align-items:center; gap:12px">
                        <i data-lucide="code-2" style="color:var(--primary)"></i>
                        <h2 style="margin:0">${c.name} <small style="font-size:12px; color:var(--text-muted)">(${id})</small></h2>
                    </div>
                    <button class="btn btn-icon-only" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>
                <div class="editor-main">
                    <div class="editor-sidebar">
                        <div style="padding:16px; font-weight:800; font-size:11px; color:var(--text-muted); border-bottom:1px solid var(--border)">AUDIT HISTORY</div>
                        <div style="flex:1; overflow-y:auto; padding:12px">
                            ${history.map(h => `
                                <div style="margin-bottom:12px; font-size:12px">
                                    <div style="font-weight:700">${h.user} <span style="font-weight:400; color:var(--text-muted)">• ${new Date(h.at).toLocaleDateString()}</span></div>
                                    <div style="color:var(--text-secondary)">${h.summary}</div>
                                </div>
                            `).join('') || '<p style="text-align:center; color:var(--text-muted); font-size:12px">No history.</p>'}
                        </div>
                    </div>
                    <div class="editor-content">
                        <div class="logic-tab-nav">
                            <button class="logic-tab-btn active" id="tab-btn-steps" onclick="CaseArchive.toggleEditorTab('steps')">Logical Steps</button>
                            <button class="logic-tab-btn" id="tab-btn-code" onclick="CaseArchive.toggleEditorTab('code')">Pytest Preview</button>
                        </div>
                        <div id="logic-editor-content" style="height:calc(100% - 60px)"></div>
                    </div>
                </div>
                <div class="editor-footer">
                    <button class="btn btn-outline" onclick="UI.closeModal()">Cancel</button>
                    <button class="btn btn-blue" onclick="CaseArchive.saveEditorChanges('${id}', '${JSON.stringify(steps).replace(/'/g, "\\'")}')">Save & Update</button>
                </div>
            </div>`;
        
        UI.modal(modalHtml);
        
        CaseArchive.toggleEditorTab = (tab) => {
            activeTab = tab;
            document.querySelectorAll('.logic-tab-btn').forEach(b => b.classList.toggle('active', b.id === `tab-btn-${tab}`));
            renderEditorUI();
        };
        
        CaseArchive.updateEditorParam = (idx, key, val) => { steps[idx].params[key] = val; pythonSource = ''; /* invalidate */ };
        
        CaseArchive.saveEditorChanges = async (cid, sJson) => {
            const payload = { steps_json: JSON.stringify(steps) };
            const res = await Auth.fetch(`/cases/${cid}`, { method: 'PUT', body: JSON.stringify(payload) });
            if(res.ok) { UI.toast('Changes saved and audited', 'success'); UI.closeModal(); await CaseArchive.list(); CaseArchive.render(); }
        };

        renderEditorUI();
        lucide.createIcons({ props: { query: '.large-editor' } });
    },

    async viewSource(id) {
        const c = State.testCases.find(x => x.id === id);
        const res = await (await Auth.fetch(`/cases/${id}/source`)).json();
        const modalHtml = `
            <div class="card" style="width:800px; max-height:80vh; display:flex; flex-direction:column">
                <div class="editor-header">
                    <div style="display:flex; align-items:center; gap:12px">
                        <i data-lucide="code" style="color:var(--primary)"></i>
                        <h2 style="margin:0">Python Source: ${c ? c.name : id}</h2>
                    </div>
                    <button class="btn btn-icon-only" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>
                <div style="flex:1; overflow:auto; background:#1a1a1a; padding:20px; color:#d4d4d4; font-family:monospace; font-size:13px; white-space:pre">
${res.source}
                </div>
                <div class="editor-footer">
                    <button class="btn btn-outline" onclick="UI.closeModal()">Close</button>
                    <button class="btn btn-blue" onclick="UI.copyToClipboard(\`${res.source.replace(/`/g, '\\`').replace(/\$/g, '\\$')}\`)">Copy to Clipboard</button>
                </div>
            </div>`;
        UI.modal(modalHtml);
        lucide.createIcons();
    },

    async loadToCanvas(id) {
        this.editLogic(id);
    },

    async viewHistory(id) {
        const history = await (await Auth.fetch(`/cases/${id}/history`)).json();
        const content = `
            <div style="width:500px; max-height:600px; overflow-y:auto">
                <h3 style="margin-bottom:20px">Audit History</h3>
                ${history.length ? history.map(h => `
                    <div style="padding:12px; border-bottom:1px solid var(--border)">
                        <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700">
                            <span>${h.user}</span>
                            <span style="color:var(--text-muted)">${new Date(h.at).toLocaleString()}</span>
                        </div>
                        <div style="margin-top:4px; font-size:13px; color:var(--text-secondary)">${h.summary}</div>
                    </div>`).join('') : '<p style="text-align:center; padding:20px; color:var(--text-muted)">No history found.</p>'}
            </div>`;
        UI.modal(content);
    },

    async viewReports(id) {
        const runs = await (await Auth.fetch(`/cases/${id}/runs`)).json();
        
        // Enhance runs with report existence check (optional, but let's at least fix the function call)
        const content = `
            <div style="width:700px">
                <h3 style="margin-bottom:20px">Execution Reports</h3>
                <table class="library-table" style="font-size:13px">
                    <thead><tr><th>Task ID</th><th>Time</th><th>Status</th><th>Report</th></tr></thead>
                    <tbody>
                        ${runs.length ? runs.map(r => `
                            <tr>
                                <td style="font-family:var(--font-mono)">${r.task_id}</td>
                                <td>${new Date(r.created_at).toLocaleString()}</td>
                                <td><span class="badge ${r.status==='completed'?'badge-green':(r.status==='failed'?'badge-red':'badge-orange')}">${r.status}</span></td>
                                <td>
                                    <div style="display:flex; gap:8px">
                                        ${r.report_url ? `<button class="btn btn-blue btn-xs" onclick="window.open('${r.report_url}', '_blank')"><i data-lucide="bar-chart-3" style="width:12px; height:12px; margin-right:4px"></i> Allure Report</button>` : ''}
                                        <button class="btn btn-outline btn-xs" onclick="UI.closeModal(); document.querySelector('.side-btn[data-tab=\\'tab-task\\']').click(); MissionLogic.openTask('${r.task_id}')">Details</button>
                                        <a href="/reports/${r.task_id}/ui_verification_report.md" target="_blank" class="btn btn-outline btn-xs" onerror="this.style.display='none'">Review Doc</a>
                                    </div>
                                </td>
                            </tr>`).join('') : '<tr><td colspan="4" style="text-align:center; padding:30px; color:var(--text-muted)">No reports found for this test case.</td></tr>'}
                    </tbody>
                </table>
            </div>`;
        UI.modal(content);
        lucide.createIcons({ props: { query: '.library-table' } });
    },

    renderComposedCanvas() {
        this.renderSkillsBar();
        const canvas = document.getElementById('composed-canvas');
        if (!canvas) return;
        
        if (State.composedSteps.length === 0) {
            canvas.innerHTML = '<div class="empty-state"><i data-lucide="layout"></i><p>Select components or ask AI to build a flow.</p></div>';
            lucide.createIcons({ props: { query: '#composed-canvas' } });
            this.renderFlowOverview(); // Call even when empty
            return;
        }

        canvas.innerHTML = State.composedSteps.map((s, idx) => `
            <div class="assembly-step">
                <div class="step-sidebar">
                    <button onclick="window.CaseArchive.moveStep(${idx}, -1)" ${idx===0?'disabled':''} title="Move Up"><i data-lucide="chevron-up"></i></button>
                    <div class="step-num">${idx + 1}</div>
                    <button onclick="window.CaseArchive.moveStep(${idx}, 1)" ${idx===State.composedSteps.length-1?'disabled':''} title="Move Down"><i data-lucide="chevron-down"></i></button>
                </div>
                <div class="step-main-body" style="display: flex; flex: 1; align-items: center; overflow: hidden;">
                    <div class="step-content">
                        <div class="step-header">
                            <span class="step-action-name">${s.action || s.action_name || 'Dynamic Action'}</span>
                            <span class="step-action-desc">${s.thought || 'Logic Block'}</span>
                        </div>
                        <div class="step-params-summary">
                            ${this.renderParamsSummary(s)}
                        </div>
                    </div>
                    <div class="step-actions" style="opacity: 1 !important; visibility: visible !important; display: flex !important;">
                        <button class="step-btn" onclick="window.CaseArchive.openStepConfig(${s.id})" title="Configure Parameters">
                            <i data-lucide="settings"></i> <span>EDIT</span>
                        </button>
                        <button class="step-btn delete" onclick="window.CaseArchive.removeStep(${s.id})" title="Delete Step">
                            <i data-lucide="trash-2"></i> <span>DEL</span>
                        </button>
                    </div>
                </div>
            </div>`).join('');
            
        lucide.createIcons({ props: { query: '#composed-canvas' } });
        this.renderFlowOverview();
    },

    renderFlowOverview() {
        const overview = document.getElementById('flow-overview');
        if (!overview) return;

        if (State.composedSteps.length === 0) {
            overview.innerHTML = '<div style="color:var(--text-muted); font-size:11px; text-align:center; padding-top:20px">Empty flow</div>';
            return;
        }

        // Aggregate consecutive identical actions if any, or just show summary
        const flowItems = State.composedSteps.map(s => {
            let name = s.action || 'Action';
            if (name.includes('.')) name = name.split('.').pop();
            return name;
        });

        overview.innerHTML = flowItems.map((name, idx) => `
            <div class="overview-node" title="${name}">${name}</div>
            ${idx < flowItems.length - 1 ? '<div class="overview-arrow"><i data-lucide="chevron-down"></i></div>' : ''}
        `).join('');

        lucide.createIcons({ props: { query: '#flow-overview' } });
    },

    renderParamsSummary(step) {
        const block = (State.registry || []).find(b => b.name === step.action);
        const schemaKeys = (block && block.steps && block.steps.parameters) ? Object.keys(block.steps.parameters) : [];
        const currentKeys = Object.keys(step.params || {});
        const allKeys = Array.from(new Set([...schemaKeys, ...currentKeys]));

        if (allKeys.length === 0) return '<span style="color:var(--text-muted); font-size:11px">No parameters</span>';
        
        return allKeys.slice(0, 5).map(k => {
            const val = step.params ? String(step.params[k] || '') : '';
            const isFilled = val.length > 0;
            const isInjected = val.includes('{{') && val.includes('}}');
            
            let displayVal = val;
            if (!isFilled) displayVal = 'unset';
            else if (displayVal.length > 12) displayVal = displayVal.substring(0, 10) + '...';

            return `<div class="param-chip ${isInjected ? 'injected' : (isFilled ? 'filled' : 'empty')}" title="${k}: ${val || 'Not set'}">
                <b>${k}</b>: ${displayVal}
            </div>`;
        }).join('') + (allKeys.length > 5 ? `<div class="param-chip">+${allKeys.length - 5} more</div>` : '');
    },

    escapeAttr(value) {
        return String(value ?? '').replace(/[&<>"']/g, ch => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;'
        }[ch]));
    },

    openStepConfig(id) {
        const step = State.composedSteps.find(s => s.id === id);
        if (!step) return;

        const block = (State.registry || []).find(b => b.name === step.action);
        if (step.action === 'mobile.launch_appium_session') {
            this.openAppiumSessionConfig(step);
            return;
        }

        const paramKeys = (block && block.steps && block.steps.parameters) ? Object.keys(block.steps.parameters) : Object.keys(step.params || {});
        const escapeAttr = this.escapeAttr;

        const content = `
            <div class="step-config-panel">
                <div class="config-header">
                    <h3>Configure: ${step.action}</h3>
                    <button class="btn btn-outline btn-xs" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>
                <div class="config-grid">
                    ${paramKeys.map(p => {
                        const meta = block?.steps?.parameters?.[p] || {};
                        const options = Array.isArray(meta.enum) ? meta.enum : [];
                        const currentValue = step.params[p] || '';
                        const inputHtml = options.length
                            ? `<select id="cfg-val-${p}" onchange="window.CaseArchive.updateParam(${step.id}, '${p}', this.value)">
                                    <option value="">Default</option>
                                    ${options.map(o => `<option value="${escapeAttr(o)}" ${currentValue === o ? 'selected' : ''}>${escapeAttr(o)}</option>`).join('')}
                               </select>`
                            : `<input type="text" id="cfg-val-${p}" value="${escapeAttr(currentValue)}" 
                                       placeholder="Enter value..."
                                       oninput="window.CaseArchive.updateParam(${step.id}, '${p}', this.value)">`;
                        return `
                        <div class="config-row">
                            <label>${p}</label>
                            <div class="config-input-group">
                                ${inputHtml}
                                <select onchange="window.CaseArchive.bindSource(${step.id}, '${p}', this.value); document.getElementById('cfg-val-${p}').value = State.composedSteps.find(s=>s.id===${step.id}).params['${p}']">
                                    <option value="">Static</option>
                                    <option value="cred" ${String(step.params[p]).includes('{{') ? 'selected' : ''}>Vault</option>
                                </select>
                            </div>
                        </div>
                    `}).join('')}
                </div>
                <div style="margin-top: 24px; display: flex; justify-content: flex-end;">
                    <button class="btn btn-blue" onclick="UI.closeModal(); window.CaseArchive.renderComposedCanvas();">Done</button>
                </div>
            </div>
        `;
        UI.modal(content);
        lucide.createIcons({ props: { query: '.step-config-panel' } });
    },

    openAppiumSessionConfig(step) {
        step.params = step.params || {};
        step.params.target_type = step.params.target_type || 'physical';
        step.params.platform = step.params.platform || 'ios';
        if (step.params.target_type === 'physical' && !step.params.udid) {
            step.params.udid = '{{mobile.udid}}';
        }
        if (step.params.target_type === 'emulator' && !step.params.appium_url) {
            step.params.appium_url = '{{mobile.appium_url}}';
        }

        const escapeAttr = this.escapeAttr;
        const targetType = step.params.target_type;
        const platform = step.params.platform;
        const devices = this.getAppiumSessionDeviceOptions(platform);
        const udidValue = step.params.udid || '{{mobile.udid}}';
        const deviceOptions = devices.length
            ? devices.map(d => {
                const value = d.udid || d.id || '';
                const label = `${d.name || value} (${d.version || 'unknown'}) [${String(d.platform || '').toUpperCase()}]`;
                return `<option value="${escapeAttr(value)}" ${udidValue === value ? 'selected' : ''}>${escapeAttr(label)}</option>`;
            }).join('')
            : '<option value="">No agent-mobile devices found</option>';

        const content = `
            <div class="step-config-panel">
                <div class="config-header">
                    <h3>Configure: ${step.action}</h3>
                    <button class="btn btn-outline btn-xs" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>
                <div class="config-grid">
                    <div class="config-row">
                        <label>target_type</label>
                        <div class="config-input-group">
                            <select id="cfg-val-target_type" onchange="window.CaseArchive.updateAppiumSessionParam(${step.id}, 'target_type', this.value)">
                                <option value="physical" ${targetType === 'physical' ? 'selected' : ''}>Physical Device</option>
                                <option value="emulator" ${targetType === 'emulator' ? 'selected' : ''}>Emulator</option>
                            </select>
                        </div>
                    </div>
                    <div class="config-row">
                        <label>platform</label>
                        <div class="config-input-group">
                            <select id="cfg-val-platform" onchange="window.CaseArchive.updateAppiumSessionParam(${step.id}, 'platform', this.value)">
                                <option value="ios" ${platform === 'ios' ? 'selected' : ''}>iOS</option>
                                <option value="android" ${platform === 'android' ? 'selected' : ''}>Android</option>
                            </select>
                        </div>
                    </div>
                    ${targetType === 'physical' ? `
	                    <div class="config-row">
	                        <label>udid</label>
	                        <div class="config-input-group">
	                            <select id="cfg-val-udid" onchange="window.CaseArchive.updateParam(${step.id}, 'udid', this.value)">
	                                <option value="{{mobile.udid}}" ${udidValue === '{{mobile.udid}}' ? 'selected' : ''}>Runner-selected device</option>
	                                ${deviceOptions}
	                            </select>
	                            <button class="btn btn-outline btn-xs" onclick="window.CaseArchive.refreshAppiumDevices(${step.id})" title="Refresh devices"><i data-lucide="refresh-cw"></i></button>
	                        </div>
                    </div>` : `
	                    <div class="config-row">
	                        <label>appium_url</label>
	                        <div class="config-input-group">
	                            <input type="text" id="cfg-val-appium_url" value="${escapeAttr(step.params.appium_url || '')}"
	                                   placeholder="{{mobile.appium_url}}"
	                                   oninput="window.CaseArchive.updateParam(${step.id}, 'appium_url', this.value)">
                                <button class="btn btn-outline btn-xs" onclick="window.CaseArchive.updateParam(${step.id}, 'appium_url', '{{mobile.appium_url}}'); window.CaseArchive.openAppiumSessionConfig(State.composedSteps.find(s=>s.id===${step.id}))">Use Placeholder</button>
	                        </div>
	                    </div>`}
                </div>
                <div style="margin-top: 24px; display: flex; justify-content: flex-end;">
                    <button class="btn btn-blue" onclick="UI.closeModal(); window.CaseArchive.renderComposedCanvas();">Done</button>
                </div>
            </div>
        `;
        UI.modal(content);
        lucide.createIcons({ props: { query: '.step-config-panel' } });

        if (targetType === 'physical' && !State.availableDevicesLoadedForLego) {
            this.refreshAppiumDevices(step.id, true);
        }
    },

    getAppiumSessionDeviceOptions(platform) {
        return (State.availableDevices || [])
            .filter(d => String(d.platform || '').toLowerCase() === platform)
            .filter(d => d.udid || d.id);
    },

    updateAppiumSessionParam(id, key, val) {
        const step = State.composedSteps.find(x => x.id === id);
        if (!step) return;
        step.params = step.params || {};
        step.params[key] = val;
        if (key === 'target_type') {
            if (val === 'physical') {
                delete step.params.appium_url;
                step.params.udid = '{{mobile.udid}}';
            }
            if (val === 'emulator') {
                delete step.params.udid;
                step.params.appium_url = '{{mobile.appium_url}}';
            }
        }
        if (key === 'platform') {
            if (step.params.target_type === 'physical') step.params.udid = '{{mobile.udid}}';
        }
        this.openAppiumSessionConfig(step);
    },

    async refreshAppiumDevices(id, silent = false) {
        if (!silent) UI.toast('Fetching agent-mobile devices...', 'info', 'lego_fetch_devices');
        try {
            const devices = await (await Auth.fetch('/mobile/available-devices')).json();
            State.availableDevices = devices;
            State.availableDevicesLoadedForLego = true;
            if (!silent) UI.toast(`Found ${devices.length} mobile devices`, 'success', 'lego_fetch_devices');
            const step = State.composedSteps.find(x => x.id === id);
            if (step && document.querySelector('.step-config-panel')) this.openAppiumSessionConfig(step);
        } catch (e) {
            if (!silent) UI.toast('Error loading agent-mobile devices', 'error', 'lego_fetch_devices');
        }
    },

    renderParamsUI(step) {
        // Keeping this for compatibility with logic editor if needed, but Craft Space now uses openStepConfig
        const block = (State.registry || []).find(b => b.name === step.action);
        const params = (block && block.steps && block.steps.parameters) ? Object.keys(block.steps.parameters) : Object.keys(step.params || {});
        
        return params.map(p => {
            return `
                <div class="param-input-row">
                    <label>${p}</label>
                    <div class="input-with-source">
                        <input type="text" value="${step.params[p] || ''}" 
                               onchange="window.CaseArchive.updateParam(${step.id}, '${p}', this.value)">
                    </div>
                </div>`;
        }).join('');
    },

    updateParam(id, key, val) { const s = State.composedSteps.find(x=>x.id===id); if(s) s.params[key]=val; },
    bindSource(id, key, source) { 
        if (source === 'cred') {
            const val = (key.toLowerCase().includes('pass') || key.toLowerCase().includes('secret')) ? '{{password}}' : '{{username}}';
            this.updateParam(id, key, val);
            this.renderComposedCanvas();
            UI.toast(`Bound ${key} to Vault Credential`, 'success');
        } else {
            UI.toast(`Binding ${key} to ${source}`, 'info'); 
        }
    },
    removeStep(id) { State.composedSteps = State.composedSteps.filter(s=>s.id!==id); this.renderComposedCanvas(); },
    moveStep(idx, dir) {
        const target = idx + dir; if (target < 0 || target >= State.composedSteps.length) return;
        const temp = State.composedSteps[idx]; State.composedSteps[idx] = State.composedSteps[target]; State.composedSteps[target] = temp;
        this.renderComposedCanvas();
    },
    clearCanvas() { State.composedSteps = []; this.renderComposedCanvas(); },

    clearAIChat() {
        State.aiChatHistory = [];
        const hist = document.getElementById('ai-chat-history');
        if (hist) hist.innerHTML = '<div class="chat-bubble ai">Session cleared. How can I help you?</div>';
        UI.toast('AI Session Cleared', 'info');
    },

    async askAI() {
        const input = document.getElementById('ai-architect-input');
        const prompt = input.value.trim(); if (!prompt) return;
        
        const userMsg = { role: 'user', content: prompt };
        State.aiChatHistory.push(userMsg);
        this.addChatMessage('user', prompt); 
        input.value = '';
        
        UI.toast('AI Architect analyzing...', 'info');
        const selectedProject = State.allProjects ? State.allProjects.find(p => p.name === this.filters.project) : null;
        try {
            const res = await Auth.fetch('/test-cases/generate', {
                method: 'POST',
                body: JSON.stringify({
                    prompt,
                    history: State.aiChatHistory.slice(0, -1),
                    group_id: selectedProject ? selectedProject.id : null
                })
            });
            const { session_id } = await res.json();
            // Polling mechanism
            const poll = async () => {
                try {
                    const r = await Auth.fetch(`/test-cases/result/${session_id}`);
                    const data = await r.json();
                    if (data.status === 'processing') {
                        setTimeout(poll, 1500);
                    } else if (data.status === 'completed') {
                        const aiMsg = data.test_case_name ? `Assembled flow for "${data.test_case_name}".` : 'Workflow assembled. Review the canvas.';
                        State.aiChatHistory.push({ role: 'assistant', content: aiMsg });
                        this.addChatMessage('ai', aiMsg);

                        const newSteps = data.steps || [];
                        State.composedSteps = newSteps.map(s => ({ ...s, id: Date.now() + Math.random(), params: s.params || {} }));
                        this.renderComposedCanvas();
                    } else {
                        throw new Error(data.error || 'Generation failed');
                    }
                } catch (err) {
                    this.addChatMessage('ai', 'Generation error: ' + err.message);
                }
            };
            poll();
        } catch (e) { 
            console.error(e);
            this.addChatMessage('ai', 'Error connecting to AI Architect.'); 
        }
    },

    addChatMessage(role, text) {
        const hist = document.getElementById('ai-chat-history'); if(!hist) return;
        const div = document.createElement('div'); div.className = `chat-bubble ${role==='user'?'user':'ai'}`; div.innerText = text;
        hist.appendChild(div); hist.scrollTop = hist.scrollHeight;
    },

    async loadFilterOptions() {
        const projects = await (await Auth.fetch('/projects')).json();
        State.allProjects = projects; // Cache projects
        document.querySelectorAll('[data-project-filter]').forEach(pSel => {
            pSel.innerHTML = '<option value="">All Projects</option>' + projects.map(p => `<option value="${p.name}" ${this.filters.project===p.name?'selected':''}>${p.name}</option>`).join('');
            // Set the actual value to ensure the select element reflects the current filter
            pSel.value = this.filters.project || '';
        });
    },
    saveArchiveState() {
        localStorage.setItem('caseArchive_filters', JSON.stringify({
            filters: { ...this.filters },
            view: this.view,
            page: this.page
        }));
    },
    setFilter(k, v) {
        this.filters[k] = v;
        this.page = 1;
        this.saveArchiveState();
        this.render();
        if (this.view === 'legos') this.renderRegistryList(document.getElementById('browser-search-input')?.value || '');
    },
    nextPage() {
        const total = (this.view === 'missions' ? (State.testCases || []) : (State.registry || [])).length;
        const totalPages = Math.ceil(total / this.pageSize) || 1;
        if (this.page < totalPages) {
            this.page++;
            const stateToSave = {
                filters: { ...this.filters },
                view: this.view,
                page: this.page
            };
            localStorage.setItem('caseArchive_filters', JSON.stringify(stateToSave));
            this.render();
        }
    },
    prevPage() {
        if (this.page > 1) {
            this.page--;
            const stateToSave = {
                filters: { ...this.filters },
                view: this.view,
                page: this.page
            };
            localStorage.setItem('caseArchive_filters', JSON.stringify(stateToSave));
            this.render();
        }
    },

    async previewCode() {
        if (!State.composedSteps.length) { UI.toast('Canvas is empty', 'warning'); return; }
        
        UI.toast('Generating preview...', 'info');
        try {
            // We use a temporary "virtual" case to get the source
            const res = await Auth.fetch('/compiler/preview', {
                method: 'POST',
                body: JSON.stringify({
                    name: "Unsaved Preview",
                    url: "http://10.160.13.190",
                    steps: State.composedSteps
                })
            });
            const { source } = await res.json();
            
            const modalHtml = `
                <div class="card" style="width:800px; max-height:80vh; display:flex; flex-direction:column">
                    <div class="editor-header">
                        <div style="display:flex; align-items:center; gap:12px">
                            <i data-lucide="code" style="color:var(--primary)"></i>
                            <h2 style="margin:0">Live Python Preview</h2>
                        </div>
                        <button class="btn btn-icon-only" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                    </div>
                    <div style="flex:1; overflow:auto; background:#1a1a1a; padding:20px; color:#d4d4d4; font-family:monospace; font-size:13px; white-space:pre">
${source}
                    </div>
                    <div class="editor-footer">
                        <button class="btn btn-outline" onclick="UI.closeModal()">Close</button>
                        <button class="btn btn-blue" onclick="UI.copyToClipboard(\`${source.replace(/`/g, '\\`').replace(/\$/g, '\\$')}\`)">Copy to Clipboard</button>
                    </div>
                </div>`;
            UI.modal(modalHtml);
            lucide.createIcons();
        } catch (e) {
            UI.toast('Failed to generate preview', 'error');
        }
    },
    async saveCanvas() {
        const projects = await (await Auth.fetch('/projects')).json();
        const isEditing = !!State.editingCaseId;
        const currentCase = isEditing ? State.testCases.find(x => x.id === State.editingCaseId) : null;

        UI.prompt(isEditing ? 'Update Test Case' : 'Save to Library', [
            { id: 'name', label: 'Case Name', type: 'text', value: currentCase ? currentCase.name : '', placeholder: 'e.g. FIC Batch User Flow' },
            { id: 'url', label: 'Default Target URL', type: 'text', value: currentCase ? currentCase.url : 'http://10.160.13.190' },
            { id: 'project', label: 'Project', type: 'select', options: projects.map(p=>({value:p.id, label:p.name})) },
            { id: 'uiux', label: 'Agentic Skills', type: 'checkbox', checked: true, description: 'Enable AI UI/UX Verification' }
        ], async (vals) => {
            const payload = {
                name: vals.name,
                url: vals.url,
                group_id: parseInt(vals.project),
                enable_uiux: vals.uiux,
                steps_json: JSON.stringify(State.composedSteps)
            };
            
            const method = isEditing ? 'PUT' : 'POST';
            const endpoint = isEditing ? `/cases/${State.editingCaseId}` : '/test-cases';
            
            const res = await Auth.fetch(endpoint, { method, body: JSON.stringify(payload) });
            if (res.ok) { 
                UI.toast(isEditing ? 'Updated successfully!' : 'Test Case saved!', 'success'); 
                State.editingCaseId = null;
                await this.list(); this.switchView('missions'); 
            }
        });
    },

    editTags(id) {
        const c = State.testCases.find(x => x.id === id);
        if (!c) return;
        CaseArchive.workingTags = [...(c.tags || [])];
        const renderModalTags = () => {
            const container = document.getElementById('modal-tag-list');
            if (!container) return;
            container.innerHTML = CaseArchive.workingTags.map((t, idx) => `
                <span class="tag-badge edit-mode">${t}<i data-lucide="x" onclick="CaseArchive.removeTagFromModal(${idx})"></i></span>
            `).join('') || '<span style="font-size:12px; color:var(--text-muted)">No tags.</span>';
            lucide.createIcons({ props: { query: '#modal-tag-list' } });
        };
        CaseArchive.removeTagFromModal = (idx) => { CaseArchive.workingTags.splice(idx,1); renderModalTags(); };
        CaseArchive.addTagFromModal = () => {
            const input = document.getElementById('new-tag-input');
            const v = input.value.trim();
            if (v) {
                CaseArchive.workingTags.push(v);
                input.value = '';
                renderModalTags();
            }
        };
        const content = `
            <div style="width:400px">
                <h3>Manage Tags: ${c.name}</h3>
                <div id="modal-tag-list" style="display:flex; flex-wrap:wrap; gap:8px; margin:16px 0; padding:12px; background:var(--background); border-radius:8px; border:1px solid var(--border)"></div>
                <div class="form-group">
                    <label>Add Tag</label>
                    <div style="display:flex; gap:8px">
                        <input type="text" id="new-tag-input" style="flex:1" onkeydown="if(event.key==='Enter') CaseArchive.addTagFromModal()">
                        <button class="btn btn-blue btn-sm" onclick="CaseArchive.addTagFromModal()">Add</button>
                    </div>
                </div>
                <div style="margin-top:24px; display:flex; gap:12px">
                    <button class="btn btn-outline" style="flex:1" onclick="UI.closeModal()">Cancel</button>
                    <button class="btn btn-blue" style="flex:1" onclick="CaseArchive.saveTags('${id}', CaseArchive.workingTags)">Save</button>
                </div>
            </div>`;
        UI.modal(content); renderModalTags();
        CaseArchive.saveTags = async (cid, tags) => {
            const res = await Auth.fetch(`/cases/${cid}/tags`, { method:'PUT', body:JSON.stringify(tags) });
            if(res.ok){ UI.toast('Tags updated','success'); UI.closeModal(); await this.list(); this.render(); }
        };
    },

    async toggleStatus(id) {
        const res = await Auth.fetch(`/cases/${id}/toggle-status`, { method: 'PATCH' });
        if (res.ok) { UI.toast('Status updated', 'success'); await this.list(); this.render(); }
    },

    async deleteCase(id) {
        UI.confirm('Are you sure you want to delete this test case permanently?', async () => {
            const res = await Auth.fetch(`/cases/${id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Test case deleted', 'success'); await this.list(); this.render(); }
        });
    },

    async run(id) {
        UI.toast('Starting execution...', 'info');
        const res = await Auth.fetch(`/test-cases/execute-case/${id}`, { method: 'POST' });
        const data = await res.json();
        if (data.run_id) {
            UI.toast(`Executor run ${data.run_id} started`, 'success');
            CaseArchive.switchTab('tab-test-runs');
            TestRunsTab.load();
        }
    },
    async export(id) { UI.toast('Generating Playwright script...', 'info'); }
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
                <td>${c.username ? `<code style="background:var(--background); padding:2px 6px; border-radius:4px">${c.username}</code>` : '<small style="color:var(--text-muted)">No product login</small>'}</td>
                <td>${c.email_user ? `<div style="font-size:12px; color:var(--text-secondary)">Email: ${c.email_user}</div><div style="font-size:11px; color:var(--text-muted)">POP3: ${c.pop3_server || 'pop.gmail.com'}</div>` : '<small style="color:var(--text-muted)">No OTP Email</small>'}</td>
                <td><span class="badge badge-blue">${c.group}</span></td>
                <td style="white-space: nowrap;">
                    <button class="btn btn-blue-outline btn-icon-only" onclick="event.stopPropagation(); window.CredentialsVault.editCredential(${c.id});" title="Edit" style="display: inline-flex;">
                        <i data-lucide="edit-2"></i>
                    </button>
                    <button class="btn btn-red-outline btn-icon-only" onclick="event.stopPropagation(); window.CredentialsVault.deleteCredential(${c.id});" title="Delete" style="display: inline-flex;">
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
            { id: 'u', label: 'Product Username (Optional)', type: 'text', placeholder: 'admin' },
            { id: 'p', label: 'Product Password (Optional)', type: 'password', placeholder: 'password' },
            { id: 'email_u', label: 'OTP Email (Optional)', type: 'text', placeholder: 'user@fortinet.com' },
            { id: 'email_p', label: 'OTP Email Password (Optional)', type: 'password', placeholder: 'email password' },
            { id: 'pop3_server', label: 'POP3 Server', type: 'text', placeholder: 'pop.gmail.com', value: 'pop.gmail.com' },
            { id: 'group_id', label: 'Assign to Group', type: 'select', options: options.map(g => ({ value: g.id, label: g.name })) }
        ], async (vals) => {
            const hasProduct = vals.u || vals.p;
            const hasEmail = vals.email_u || vals.email_p;
            if (!vals.name || !vals.group_id) throw new Error('Name and group are required');
            if (hasProduct && !(vals.u && vals.p)) throw new Error('Product username and password must be provided together');
            if (hasEmail && !(vals.email_u && vals.email_p)) throw new Error('OTP email and password must be provided together');
            if (!hasProduct && !hasEmail) throw new Error('Provide product credentials, OTP email credentials, or both');
            const res = await Auth.fetch('/credentials', { method: 'POST', body: JSON.stringify({
                name: vals.name, u: vals.u, p: vals.p, email_u: vals.email_u, email_p: vals.email_p, pop3_server: vals.pop3_server || 'pop.gmail.com', group_id: parseInt(vals.group_id)
            }) });
            if (res.ok) { UI.toast('Credential Saved', 'success'); this.render(); }
        });
    },

    async editCredential(id) {
        const allGroups = await (await Auth.fetch('/groups/list')).json();
        const myProfile = await (await Auth.fetch('/user/profile')).json();
        const isAdmin = State.role === 'admin';
        const options = isAdmin ? allGroups : myProfile.groups;

        // Fetch existing credential data
        const creds = await (await Auth.fetch('/credentials')).json();
        const cred = creds.find(c => c.id === id);
        if (!cred) return;

        UI.prompt('Edit Credential', [
            { id: 'name', label: 'Label Name', type: 'text', placeholder: 'e.g. FortiGate Prod', value: cred.name },
            { id: 'u', label: 'Product Username (Optional)', type: 'text', placeholder: 'admin', value: cred.username || '' },
            { id: 'p', label: 'Product Password (blank keeps unchanged)', type: 'password', placeholder: 'password', togglePassword: true },
            { id: 'clear_product', label: 'Clear Product Login', type: 'checkbox', description: 'Remove product username and password from this credential.' },
            { id: 'email_u', label: 'OTP Email (Optional)', type: 'text', placeholder: 'user@fortinet.com', value: cred.email_user || '' },
            { id: 'email_p', label: 'OTP Email Password (blank keeps unchanged)', type: 'password', placeholder: 'email password', togglePassword: true },
            { id: 'pop3_server', label: 'POP3 Server', type: 'text', placeholder: 'pop.gmail.com', value: cred.pop3_server || 'pop.gmail.com' },
            { id: 'clear_email', label: 'Clear OTP Email', type: 'checkbox', description: 'Remove OTP email and password from this credential.' },
            { id: 'group_id', label: 'Assign to Group', type: 'select', options: options.map(g => ({ value: g.id, label: g.name })), value: cred.group_id }
        ], async (vals) => {
            if (!vals.name || !vals.group_id) throw new Error('Name and group are required');
            if (!vals.clear_product && (vals.u || vals.p) && !(vals.u && (vals.p || cred.password))) {
                throw new Error('Product username and password must be provided together');
            }
            if (!vals.clear_email && (vals.email_u || vals.email_p) && !(vals.email_u && (vals.email_p || cred.email_pass))) {
                throw new Error('OTP email and password must be provided together');
            }
            const body = {
                name: vals.name,
                u: vals.u,
                group_id: parseInt(vals.group_id),
                pop3_server: vals.pop3_server || 'pop.gmail.com',
                clear_product: vals.clear_product,
                clear_email: vals.clear_email
            };
            // Only include password if changed
            if (vals.p) {
                body.p = vals.p;
            }
            body.email_u = vals.email_u;
            if (vals.email_p) body.email_p = vals.email_p;

            const res = await Auth.fetch(`/credentials/${id}`, { method: 'PUT', body: JSON.stringify(body) });
            if (res.ok) { UI.toast('Credential Updated', 'success'); this.render(); }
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
        let containerId = 'tab-admin-users';
        if (subview === 'groups') containerId = 'tab-admin-groups';
        if (subview === 'logs') containerId = 'tab-admin-logs';
        if (subview === 'mobile-apps') containerId = 'tab-admin-mobile-apps';
        
        const c = document.getElementById(containerId);
        if (!c) return;
        
        c.innerHTML = '<div style="padding:40px; text-align:center"><div class="spinner" style="margin:0 auto"></div></div>';
        
        const views = {
            users: { title: 'User Management', icon: 'users' },
            groups: { title: 'Group Management', icon: 'layers' },
            logs: { title: 'Log Center (ELK Style)', icon: 'terminal' },
            'mobile-apps': { title: 'Mobile Applications', icon: 'smartphone' }
        };
        const currentView = views[subview];
        
        let headerHtml = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="${currentView.icon}"></i><h2 style="margin:0">${currentView.title}</h2></div>`;
        
        if (subview === 'groups') {
            headerHtml += `<button class="btn btn-blue" style="margin-left:auto" onclick="window.AdminPanel.createGroup()"><i data-lucide="plus"></i> Create Group</button>`;
        } else if (subview === 'mobile-apps') {
            headerHtml += `<button class="btn btn-blue" style="margin-left:auto" onclick="window.AdminPanel.editMobileApp()"><i data-lucide="plus"></i> Register App</button>`;
        } else if (subview === 'logs') {
            headerHtml += `
                <div class="header-actions" style="margin-left:auto; display:flex; gap:12px">
                    <div style="position:relative; display:flex; align-items:center">
                        <input type="text" id="log-search-input" placeholder="Search keywords or IDs..." class="btn-outline btn-sm" style="width:280px; padding-right:30px" oninput="window.AdminPanel.handleLogFilterChange()">
                        <i data-lucide="x" style="position:absolute; right:8px; width:14px; height:14px; cursor:pointer; opacity:0.5" onclick="document.getElementById('log-search-input').value=''; window.AdminPanel.handleLogFilterChange()"></i>
                    </div>
                    <select id="log-level-filter" class="btn-outline btn-sm" onchange="window.AdminPanel.handleLogFilterChange()">
                        <option value="">All Levels</option>
                        <option value="INFO">INFO</option>
                        <option value="WARNING">WARNING</option>
                        <option value="ERROR">ERROR</option>
                    </select>
                    <button class="btn btn-outline btn-sm" onclick="window.AdminPanel.renderLogs()"><i data-lucide="refresh-cw"></i></button>
                </div>`;
        }
        
        headerHtml += `</div><div id="admin-${subview}-content"></div>`;
        c.innerHTML = headerHtml;
        
        try {
            if (subview === 'users') await this.renderUsers(); 
            else if (subview === 'groups') await this.renderGroups();
            else if (subview === 'mobile-apps') await this.renderMobileApps();
            else await this.renderLogs();
        } catch (e) {
            c.innerHTML += `<div style="padding:20px; color:var(--danger)">Failed to load data: ${e.message}</div>`;
        }
        lucide.createIcons({ props: { query: containerId } });
    },

    async renderMobileApps() {
        const container = document.getElementById('admin-mobile-apps-content');
        if (!container) return;
        container.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>App Name</th><th>Platform</th><th>Package / Bundle ID</th><th style="width:120px">Actions</th></tr></thead><tbody id="admin-mobile-app-table-body"></tbody></table><div id="admin-mobile-apps-pagination"></div></div>`;
        const res = await Auth.fetch(`/mobile/apps?page=${State.adminMobileAppsPage}&page_size=${State.pageSize}`);
        const data = await res.json();
        const apps = data.items;
        document.getElementById('admin-mobile-app-table-body').innerHTML = apps.map(a => `<tr><td><strong>${a.name}</strong></td><td><span class="badge ${a.platform==='android'?'badge-green':'badge-blue'}">${a.platform.toUpperCase()}</span></td><td><code style="font-size:12px">${a.package_id}</code></td><td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" onclick='window.AdminPanel.editMobileApp(${JSON.stringify(a).replace(/'/g, "&apos;")})'><i data-lucide="edit"></i></button><button class="btn btn-outline btn-icon-only btn-red-outline" onclick="window.AdminPanel.deleteMobileApp(${a.id}, '${a.name}')"><i data-lucide="trash-2"></i></button></div></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-mobile-app-table-body' } });
        UI.renderPagination('admin-mobile-apps-pagination', State.adminMobileAppsPage, Math.ceil(data.total / State.pageSize), (p) => { State.adminMobileAppsPage = p; this.renderMobileApps(); }, State.pageSize, (s) => { State.pageSize = s; State.adminMobileAppsPage = 1; this.renderMobileApps(); }, data.total);
    },

    async editMobileApp(app = null) {
        UI.prompt(app ? 'Edit Application' : 'Register New App', [
            { id: 'name', label: 'Display Name', type: 'text', placeholder: 'e.g. FortiToken Mobile', value: app ? app.name : '' },
            { id: 'platform', label: 'Platform', type: 'select', options: [{value:'android', label:'Android'}, {value:'ios', label:'iOS'}], value: app ? app.platform : 'android' },
            { id: 'package_id', label: 'Package / Bundle ID', type: 'text', placeholder: 'e.g. com.fortinet.ftm', value: app ? app.package_id : '' }
        ], async (vals) => {
            if (!vals.name || !vals.package_id) { UI.toast('Name and Package ID required', 'warning'); return; }
            const payload = { ...vals };
            if (app) payload.id = app.id;
            const res = await Auth.fetch('/mobile/apps', { method: 'POST', body: JSON.stringify(payload) });
            if (res.ok) { UI.toast('Saved successfully', 'success'); this.renderMobileApps(); }
        });
        
        // Populate values if editing
        if (app) {
            setTimeout(() => {
                document.getElementById('prompt-name').value = app.name;
                document.getElementById('prompt-platform').value = app.platform;
                document.getElementById('prompt-package_id').value = app.package_id;
            }, 100);
        }
    },

    async deleteMobileApp(id, name) {
        UI.confirm(`Delete application "${name}"?`, async () => {
            const res = await Auth.fetch(`/mobile/apps/${id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Deleted', 'success'); this.renderMobileApps(); }
        });
    },

    handleLogFilterChange() {
        State.adminLogsPage = 1;
        this.renderLogs();
    },
    async renderLogs() {
        const container = document.getElementById('admin-logs-content');
        if (!container) return;
        
        const q = document.getElementById('log-search-input')?.value || '';
        const level = document.getElementById('log-level-filter')?.value || '';
        
        // Initial state or when search is cleared
        if (!q) {
            container.innerHTML = `
                <div style="padding:60px; text-align:center; color:var(--text-secondary)">
                    <i data-lucide="search" style="width:48px; height:48px; margin-bottom:16px; opacity:0.3"></i>
                    <p>Enter a <strong>Mission ID</strong> or <strong>Run ID</strong> above to fetch execution logs.</p>
                    <small style="opacity:0.6">Only mission and test case logs are searchable here.</small>
                </div>`;
            lucide.createIcons({ props: { query: container.id } });
            return;
        }

        container.innerHTML = `
            <div class="card" style="padding:0; overflow:hidden; background:#0d1117">
                <table class="log-table" style="font-family:var(--font-mono); font-size:11px; border-collapse: collapse; width:100%">
                    <thead style="background:#161b22; color:#8b949e">
                        <tr>
                            <th style="width:160px; padding:10px">Timestamp</th>
                            <th style="width:80px">Level</th>
                            <th style="width:140px">Context (Mission/Run)</th>
                            <th style="width:100px">Module</th>
                            <th style="width:120px">Task ID</th>
                            <th>Message</th>
                        </tr>
                    </thead>
                    <tbody id="admin-log-table-body" style="color:#c9d1d9">
                        <tr><td colspan="6" style="text-align:center; padding:40px"><div class="spinner" style="margin:0 auto"></div></td></tr>
                    </tbody>
                </table>
            </div>
            <div id="admin-logs-pagination" style="margin-top:16px"></div>`;

        try {
            const url = `/admin/logs?q=${encodeURIComponent(q)}&level=${level}&page=${State.adminLogsPage}&page_size=${State.adminLogsPageSize}`;
            const data = await (await Auth.fetch(url)).json();
            const logs = data.items;
            const total = data.total;
            
            const tbody = document.getElementById('admin-log-table-body');
            if (logs.length === 0) {
                tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:20px">No logs found for this search</td></tr>';
                document.getElementById('admin-logs-pagination').innerHTML = '';
                return;
            }

            tbody.innerHTML = logs.map(l => {
                let levelColor = '#8b949e';
                let levelIcon = 'info';
                if (l.level === 'ERROR') { levelColor = '#ff7b72'; levelIcon = 'alert-circle'; }
                else if (l.level === 'WARNING') { levelColor = '#d29922'; levelIcon = 'alert-triangle'; }
                else if (l.level === 'INFO') { levelColor = '#58a6ff'; levelIcon = 'info'; }

                const moduleColors = {
                    'Planner': '#ff7b72',
                    'Thinker': '#d29922',
                    'Worker': '#79c0ff',
                    'Composer': '#bc8cff',
                    'API': '#3fb950',
                    'Prosecutor': '#f1e05a'
                };
                const modCol = moduleColors[l.module] || '#8b949e';

                return `
                    <tr style="border-bottom: 1px solid #21262d; vertical-align:top">
                        <td style="padding:10px; color:#8b949e; white-space:nowrap">${new Date(l.created_at).toLocaleString()}</td>
                        <td style="padding:10px">
                            <div style="display:flex; align-items:center; gap:6px; color:${levelColor}; font-weight:bold">
                                <i data-lucide="${levelIcon}" style="width:14px; height:14px"></i>
                                <span>${l.level}</span>
                            </div>
                        </td>
                        <td style="padding:10px"><span style="color:#f1e05a; font-size:10px">${l.context || 'System'}</span></td>
                        <td style="padding:10px"><span class="badge" style="background:${modCol}20; color:${modCol}; border:1px solid ${modCol}40; font-size:10px; padding:1px 6px">${l.module || 'System'}</span></td>
                        <td style="padding:10px"><span style="color:#bc8cff; font-weight:bold; cursor:pointer" onclick="document.getElementById('log-search-input').value='${l.task_id}'; window.AdminPanel.handleLogFilterChange()">${l.task_id || '--'}</span></td>
                        <td style="padding:10px; line-height:1.5; white-space:pre-wrap; word-break:break-all; position:relative">
                            ${l.message}
                            <button class="btn-icon-only" style="position:absolute; top:4px; right:4px; opacity:0; transition:opacity 0.2s" onclick="navigator.clipboard.writeText(\`${l.message.replace(/`/g, '\\`').replace(/\$/g, '\\$')}\`); UI.toast('Copied to clipboard', 'info')" title="Copy message">
                                <i data-lucide="copy" style="width:12px; height:12px"></i>
                            </button>
                        </td>
                    </tr>`;
            }).join('');

            lucide.createIcons({ props: { query: '#admin-log-table-body' } });

            // Add hover effect for copy button
            const rows = tbody.querySelectorAll('tr');
            rows.forEach(r => {
                const btn = r.querySelector('button');
                if (btn) {
                    r.onmouseenter = () => btn.style.opacity = '1';
                    r.onmouseleave = () => btn.style.opacity = '0';
                }
            });

            UI.renderPagination('admin-logs-pagination', State.adminLogsPage, Math.ceil(total / State.adminLogsPageSize), (p) => {
                State.adminLogsPage = p;
                this.renderLogs();
            }, State.adminLogsPageSize, (s) => {
                State.adminLogsPageSize = s;
                State.adminLogsPage = 1;
                this.renderLogs();
            }, total);

        } catch (e) {
            document.getElementById('admin-log-table-body').innerHTML = `<tr><td colspan="6" style="text-align:center; color:var(--danger)">Error: ${e.message}</td></tr>`;
        }
    },
    async renderUsers() {
        const container = document.getElementById('admin-users-content');
        if (!container) return;
        container.innerHTML = `<div class="card" style="padding:0; overflow:hidden"><table><thead><tr><th>Username</th><th>Role</th><th>Groups</th><th style="width:200px">Actions</th></tr></thead><tbody id="admin-user-table-body"></tbody></table><div id="admin-users-pagination"></div></div>`;
        const res = await Auth.fetch(`/admin/users?page=${State.adminUsersPage}&page_size=${State.pageSize}`);
        const data = await res.json();
        const users = data.items;
        document.getElementById('admin-user-table-body').innerHTML = users.map(u => `<tr><td><strong>${u.username}</strong></td><td><span class="badge ${u.role==='admin'?'badge-green':'badge-blue'}">${u.role}</span></td><td><div id="user-groups-${u.id}" style="display:flex; flex-wrap:wrap; gap:4px">${u.groups.map(g => `<span class="badge" style="background:#f1f5f9; color:#475569; padding:2px 8px">${g.name} ${u.username === State.user || State.role==='admin' ? `<span onclick="window.AdminPanel.removeUserFromGroup(${u.id}, ${g.id}, '${u.username}')" style="cursor:pointer; margin-left:4px; font-weight:800">&times;</span>` : ''}</span>`).join('')}</div></td><td><div style="display:flex; gap:8px"><button class="btn btn-outline btn-icon-only" title="Role" onclick="window.AdminPanel.changeUserRole(${u.id}, '${u.username}', '${u.role}')"><i data-lucide="shield"></i></button><button class="btn btn-outline btn-icon-only" title="Password" onclick="window.AdminPanel.changeUserPassword(${u.id}, '${u.username}')"><i data-lucide="key"></i></button><button class="btn btn-outline btn-icon-only" title="Add Group" onclick="window.AdminPanel.manageUserGroups(${u.id}, '${u.username}')"><i data-lucide="plus-circle"></i></button>${u.username !== State.user && u.role !== 'admin' ? `<button class="btn btn-red-outline btn-icon-only" title="Delete User" onclick="window.AdminPanel.deleteUser(${u.id}, '${u.username}')"><i data-lucide="user-minus"></i></button>` : ''}</div></td></tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-user-table-body' } });
        UI.renderPagination('admin-users-pagination', State.adminUsersPage, Math.ceil(data.total / State.pageSize), (p) => { State.adminUsersPage = p; this.renderUsers(); }, State.pageSize, (s) => { State.pageSize = s; State.adminUsersPage = 1; this.renderUsers(); }, data.total);
    },
    async deleteUser(uid, uname) {
        UI.confirm(`Are you sure you want to delete user "${uname}"? This action cannot be undone.`, async () => {
            const res = await Auth.fetch(`/admin/users/${uid}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('User deleted', 'success'); this.renderUsers(); } else { const d = await res.json(); UI.toast(d.detail || 'Failed to delete user', 'error'); }
        });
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
        const isMe = String(uname) === String(State.user);
        const fields = isMe ? [
            { id: 'old_p', label: 'Current Password', type: 'password', placeholder: 'Old Password' },
            { id: 'new_p', label: 'New Password', type: 'password', placeholder: 'New Password' },
            { id: 'confirm_p', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }
        ] : [
            { id: 'new_p', label: 'New Password', type: 'password', placeholder: 'New Password' },
            { id: 'confirm_p', label: 'Confirm New', type: 'password', placeholder: 'Confirm' }
        ];

        UI.prompt(`Update Password: ${uname}`, fields, async (vals) => {
            if (!vals.new_p || !vals.confirm_p) { throw new Error('New password and confirmation are required'); }
            if (vals.new_p !== vals.confirm_p) { throw new Error('Passwords do not match'); }
            if (isMe && !vals.old_p) { throw new Error('Current password is required to change your own password'); }

            const url = isMe ? '/user/change-password' : `/admin/users/${uid}/reset-password`;
            const payload = isMe ? { old_p: vals.old_p, new_p: vals.new_p } : { new_p: vals.new_p };
            
            const res = await Auth.fetch(url, { 
                method: 'POST', 
                body: JSON.stringify(payload) 
            });
            
            if (res.ok) {
                UI.toast('Password updated successfully', 'success');
            } else {
                const errorData = await res.json().catch(() => ({}));
                throw new Error(errorData.detail || 'Failed to update password');
            }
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
                <div id="admin-groups-pagination"></div>
            </div>`;
        const res = await Auth.fetch(`/admin/groups/detail?page=${State.adminGroupsPage}&page_size=${State.pageSize}`);
        const data = await res.json();
        const groups = data.items;
        document.getElementById('admin-group-table-body').innerHTML = groups.map(g => `
            <tr>
                <td><strong>${g.name}</strong></td>
                <td><span class="badge badge-blue">${g.users.length} Users</span></td>
                <td>
                    ${g.name !== 'Global' ? `
                        <button class="btn btn-red-outline btn-icon-only" title="Delete Group" onclick="window.AdminPanel.deleteGroup(${g.id}, '${g.name}')">
                            <i data-lucide="trash-2"></i>
                        </button>` : ''}
                </td>
            </tr>`).join('');
        lucide.createIcons({ props: { query: '#admin-group-table-body' } });
        UI.renderPagination('admin-groups-pagination', State.adminGroupsPage, Math.ceil(data.total / State.pageSize), (p) => { State.adminGroupsPage = p; this.renderGroups(); }, State.pageSize, (s) => { State.pageSize = s; State.adminGroupsPage = 1; this.renderGroups(); }, data.total);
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
                    <div id="admin-tools-pagination"></div>
                </div>
            </div>`;
        await this.render();
        lucide.createIcons({ props: { query: '#tab-admin-tools' } });
    },
    async render() {
        const tbody = document.getElementById('admin-tools-table-body');
        try {
            const res = await Auth.fetch(`/admin/tools?page=${State.adminToolsPage}&page_size=${State.pageSize}`);
            const data = await res.json();
            const tools = data.items;
            tbody.innerHTML = tools.map(t => `
                <tr>
                    <td><strong>${t.name}</strong></td>
                    <td><span style="font-size:13px; color:var(--text-secondary)">${t.description}</span></td>
                    <td><span class="badge ${t.status==='active'?'badge-green':'badge-orange'}">${t.status.toUpperCase()}</span></td>
                </tr>`).join('');
            UI.renderPagination('admin-tools-pagination', State.adminToolsPage, Math.ceil(data.total / State.pageSize), (p) => { State.adminToolsPage = p; this.render(); }, State.pageSize, (s) => { State.pageSize = s; State.adminToolsPage = 1; this.render(); }, data.total);
        } catch (e) {
            tbody.innerHTML = `<tr><td colspan="3" style="text-align:center; padding:20px; color:var(--danger)">Failed to load tools: ${e.message}</td></tr>`;
        }
    }
};

const ConfigMap = {
    async load() {
        const c = document.getElementById('tab-knowledge');
        c.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="file-code"></i><h2>Resource ConfigMap</h2></div>
                <button class="btn btn-blue btn-header" onclick="ConfigMap.uploadPrompt()" style="margin-left:auto">
                    <i data-lucide="upload"></i> Upload Config
                </button>
            </div>
            <div class="card" style="padding:0; overflow:hidden">
                <table>
                    <thead>
                        <tr>
                            <th>Label Name</th>
                            <th>Filename</th>
                            <th>Group</th>
                            <th>Created</th>
                            <th style="width:100px">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="config-table-body"></tbody>
                </table>
            </div>`;
        await this.render();
        lucide.createIcons({ props: { query: '#tab-knowledge' } });
    },
    async render() {
        const tbody = document.getElementById('config-table-body');
        tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:20px"><div class="spinner" style="margin:0 auto"></div></td></tr>';
        const res = await Auth.fetch('/config-maps');
        const maps = await res.json();
        
        if (maps.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:40px; color:var(--text-muted)">No configuration files found.</td></tr>';
            return;
        }
        
        tbody.innerHTML = maps.map(m => `
            <tr>
                <td><strong>${m.name}</strong></td>
                <td><code style="background:var(--background); padding:2px 6px; border-radius:4px">${m.filename}</code></td>
                <td><span class="badge badge-blue">${m.group_name}</span></td>
                <td>${new Date(m.created_at).toLocaleString()}</td>
                <td>
                    <div style="display:flex; gap:8px">
                        <button class="btn btn-outline btn-icon-only" onclick="ConfigMap.view(${m.id})" title="View Content">
                            <i data-lucide="eye"></i>
                        </button>
                        <button class="btn btn-outline btn-icon-only" onclick="ConfigMap.download(${m.id})" title="Download">
                            <i data-lucide="download"></i>
                        </button>
                        <button class="btn btn-red-outline btn-icon-only" onclick="ConfigMap.delete(${m.id})" title="Delete">
                            <i data-lucide="trash-2"></i>
                        </button>
                    </div>
                </td>
            </tr>`).join('');
        lucide.createIcons({ props: { query: '#config-table-body' } });
    },
    async view(id) {
        const res = await Auth.fetch(`/config-maps/${id}/content`);
        const blob = await res.blob();
        const text = await blob.text();
        
        // Large file protection: limit preview to 100KB
        const limit = 100 * 1024;
        let displayContent = text;
        let warning = '';
        if (blob.size > limit) {
            displayContent = text.substring(0, limit) + "\n\n... [ TRUNCATED DUE TO SIZE ] ...";
            warning = `<div style="background:#fff7ed; color:#9a3412; padding:8px 12px; font-size:12px; border-radius:6px; margin-bottom:12px; display:flex; align-items:center; gap:8px">
                <i data-lucide="alert-triangle" style="width:16px"></i> Large file detected (${(blob.size/1024).toFixed(1)} KB). Showing first 100KB only.
            </div>`;
        }

        const content = `
            <div style="width:900px; max-height:80vh; display:flex; flex-direction:column; padding:20px">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px">
                    <h3 style="margin:0">Configuration Preview</h3>
                    <button class="btn btn-icon-only" onclick="UI.closeModal()"><i data-lucide="x"></i></button>
                </div>
                ${warning}
                <div class="code-preview-area" style="flex:1; min-height:400px; font-size:12px">${displayContent.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")}</div>
                <div style="margin-top:20px; display:flex; justify-content:flex-end">
                    <button class="btn btn-blue" onclick="ConfigMap.download(${id})"><i data-lucide="download"></i> Download Full File</button>
                </div>
            </div>`;
        UI.modal(content);
        lucide.createIcons({ props: { query: '.overlay' } });
    },
    async download(id) {
        const res = await Auth.fetch(`/config-maps/${id}/content`);
        const blob = await res.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        
        // Try to get filename from list
        const maps = await (await Auth.fetch('/config-maps')).json();
        const map = maps.find(m => m.id === id);
        
        a.href = url;
        a.download = map ? map.filename : `config_${id}.txt`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        a.remove();
    },
    async uploadPrompt() {
        const allGroups = await (await Auth.fetch('/groups/list')).json();
        const profile = await (await Auth.fetch('/user/profile')).json();
        const myGroups = State.role === 'admin' ? allGroups : profile.groups;

        const content = `
            <div style="width:450px">
                <h3 style="margin-bottom:20px">Upload Configuration</h3>
                <div class="form-group">
                    <label>Label Name</label>
                    <input type="text" id="config-name" placeholder="e.g. FGT Production YAML" style="width:100%">
                </div>
                <div class="form-group">
                    <label>Target Group</label>
                    <select id="config-group" style="width:100%">
                        ${myGroups.map(g => `<option value="${g.id}">${g.name}</option>`).join('')}
                    </select>
                </div>
                <div class="form-group">
                    <label>File (YAML/JSON/txt...)</label>
                    <input type="file" id="config-file" style="width:100%">
                </div>
                <div style="margin-top:32px; display:flex; gap:12px">
                    <button class="btn btn-outline" style="flex:1" onclick="UI.closeModal()">Cancel</button>
                    <button class="btn btn-blue" style="flex:1" onclick="ConfigMap.doUpload()">Upload</button>
                </div>
            </div>`;
        UI.modal(content);
    },
    async doUpload() {
        const name = document.getElementById('config-name').value;
        const groupId = document.getElementById('config-group').value;
        const fileInput = document.getElementById('config-file');
        if (!name || !fileInput.files[0]) return UI.toast('Missing required fields', 'warning');

        const formData = new FormData();
        formData.append('name', name);
        formData.append('group_id', groupId);
        formData.append('file', fileInput.files[0]);

        const res = await Auth.fetch('/config-maps', {
            method: 'POST',
            body: formData,
            headers: {} // Let browser set form-data boundary
        });

        if (res.ok) {
            UI.toast('Configuration uploaded', 'success');
            UI.closeModal();
            this.load();
        }
    },
    async delete(id) {
        UI.confirm('Delete this configuration?', async () => {
            const res = await Auth.fetch(`/config-maps/${id}`, { method: 'DELETE' });
            if (res.ok) { UI.toast('Deleted', 'success'); this.render(); }
        });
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


// Initialize Navigation on Load
document.addEventListener('DOMContentLoaded', () => {
    if (new URLSearchParams(window.location.search).get('share')) return;
    // 1. Expand only the group containing the active tab
    const activeBtn = document.querySelector('.side-btn.active');
    if (activeBtn) {
        const parentGroup = activeBtn.closest('.nav-group');
        if (parentGroup) parentGroup.classList.add('expanded');
    }

    // 2. Initial load for the default active tab
    if (activeBtn) {
        const t = activeBtn.dataset.tab;
        if (t !== 'tab-batch-planner' && window.CaseArchive) CaseArchive.stopBatchPolling();
        // Hide all tabs first
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        
        // Show the target tab
        const target = (t === 'tab-task') ? document.getElementById('mission-viewport') : document.getElementById(t);
        if (target) target.classList.add('active');

        if (t === 'tab-task') Generator.load();
        else if (t === 'tab-test-cases') { CaseArchive.view = 'missions'; CaseArchive.load(); }
        else if (t === 'tab-batch-planner') { CaseArchive.view = 'batch'; CaseArchive.load(); }
        else if (t === 'tab-craft-space') { CaseArchive.view = 'legos'; CaseArchive.load(); }
    }
});

// Expose objects to global scope for onclick handlers
window.MissionLogic = MissionLogic;
window.MissionView = MissionView;
window.Generator = Generator;
window.State = State;
window.UI = UI;
window.togglePasswordVisibility = UI.togglePasswordVisibility.bind(UI);
window.Auth = Auth;
window.Onboarding = Onboarding;
window.CaseArchive = CaseArchive;
window.CommunityCenter = CommunityCenter;
window.ToolManagement = ToolManagement;
