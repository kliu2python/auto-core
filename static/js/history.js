const HistoryTab = {
    page: 1,
    pageSize: 10,
    stats: null,
    tasks: [],
    viewMode: 'grouped', 
    filterProject: '',

    async load() {
        const container = document.getElementById('tab-history');
        if (!container) return;

        container.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="history"></i><h2>AI Mission History</h2></div>
                <div style="margin-left:auto; display:flex; gap:12px; align-items:center;">
                    <select id="history-project-filter" class="btn-outline btn-sm" style="min-width:140px;" onchange="HistoryTab.setFilter(this.value)">
                        <option value="">All Projects</option>
                    </select>
                    <button class="btn btn-blue btn-header" onclick="CaseArchive.switchTab('tab-task')">
                        <i data-lucide="plus"></i> New Mission
                    </button>
                </div>
            </div>
            <div id="history-stats-container" class="history-stats-grid"></div>
            <div id="history-table-container" class="card" style="padding:0; overflow:hidden; margin-top:20px">
                <table>
                    <thead id="history-table-head"></thead>
                    <tbody id="history-table-body"></tbody>
                </table>
            </div>
            <div class="pagination" id="history-pagination"></div>
        `;

        await Promise.all([this.loadStats(), this.loadTasks(), this.loadProjects()]);
        this.renderStats();
        this.renderTable();
        lucide.createIcons({ props: { query: '#tab-history' } });
    },

    async loadStats() {
        try {
            const res = await Auth.fetch('/history/stats');
            this.stats = await res.json();
        } catch (e) {
            console.error("Failed to load history stats", e);
        }
    },

    async loadTasks() {
        try {
            const res = await Auth.fetch('/tasks');
            this.tasks = await res.json();
        } catch (e) {
            console.error("Failed to load history tasks", e);
        }
    },

    renderStats() {
        const container = document.getElementById('history-stats-container');
        if (!container || !this.stats) return;

        const { total_runs, success_rate, avg_duration, failed_count } = this.stats;

        container.innerHTML = `
            <div class="stat-card">
                <div class="stat-icon" style="background:rgba(59,130,246,0.1); color:var(--primary)"><i data-lucide="activity"></i></div>
                <div class="stat-info">
                    <div class="stat-label">Total Executions</div>
                    <div class="stat-value">${total_runs}</div>
                </div>
            </div>
            <div class="stat-card">
                <div class="stat-icon" style="background:rgba(34,197,94,0.1); color:var(--success)"><i data-lucide="check-circle"></i></div>
                <div class="stat-info">
                    <div class="stat-label">Success Rate</div>
                    <div class="stat-value text-green">${success_rate}%</div>
                </div>
            </div>
            <div class="stat-card">
                <div class="stat-icon" style="background:rgba(168,85,247,0.1); color:var(--purple)"><i data-lucide="clock"></i></div>
                <div class="stat-info">
                    <div class="stat-label">Avg. Duration</div>
                    <div class="stat-value">${Math.round(avg_duration)}s</div>
                </div>
            </div>
            <div class="stat-card">
                <div class="stat-icon" style="background:rgba(239,68,68,0.1); color:var(--danger)"><i data-lucide="alert-triangle"></i></div>
                <div class="stat-info">
                    <div class="stat-label">Failed Runs</div>
                    <div class="stat-value text-red">${failed_count}</div>
                </div>
            </div>
        `;
        lucide.createIcons({ props: { query: '#history-stats-container' } });
    },

    async loadProjects() {
        try {
            const res = await Auth.fetch('/projects');
            const projects = await res.json();
            const sel = document.getElementById('history-project-filter');
            if (sel) {
                sel.innerHTML = '<option value="">All Projects</option>' + 
                    projects.map(p => `<option value="${p.name}" ${this.filterProject === p.name ? 'selected' : ''}>${p.name}</option>`).join('');
            }
        } catch (e) {}
    },

    setFilter(proj) {
        this.filterProject = proj;
        this.page = 1;
        this.renderTable();
    },

    renderTable() {
        const body = document.getElementById('history-table-body');
        const head = document.getElementById('history-table-head');
        const pag = document.getElementById('history-pagination');
        if (!body || !head) return;

        let filtered = this.tasks;
        if (this.filterProject) {
            filtered = filtered.filter(t => t.group === this.filterProject);
        }

        this.renderMissionTable(filtered, head, body, pag);
    },

    renderMissionTable(tasks, head, body, pag) {
        head.innerHTML = `
            <tr>
                <th>Mission</th>
                <th style="width:120px">Project</th>
                <th style="width:120px">Status</th>
                <th style="width:140px">Started</th>
                <th style="width:140px">Finished</th>
                <th style="width:120px">Actions</th>
            </tr>`;

        const sorted = [...tasks].sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
        const total = sorted.length;

        if (total === 0) {
            body.innerHTML = `<tr><td colspan="6" style="text-align:center; padding:60px; color:var(--text-muted)">No AI missions found.</td></tr>`;
            if (pag) pag.innerHTML = '';
            return;
        }

        const start = (this.page - 1) * this.pageSize;
        const end = Math.min(start + this.pageSize, total);
        const pageData = sorted.slice(start, start + this.pageSize);

        body.innerHTML = pageData.map(t => `
            <tr>
                <td><div style="font-weight:700">${t.goal || t.id}</div><div style="font-size:10px; color:var(--text-muted)">${t.id}</div></td>
                <td><span class="badge" style="background:#f1f5f9; color:#475569">${t.group || 'Global'}</span></td>
                <td><span class="status-pill status-${t.status}">${(t.status || 'unknown').toUpperCase()}</span></td>
                <td style="font-size:12px; color:var(--text-secondary)">${t.started_at ? new Date(t.started_at).toLocaleString() : '-'}</td>
                <td style="font-size:12px; color:var(--text-secondary)">${t.finished_at ? new Date(t.finished_at).toLocaleString() : '-'}</td>
                <td>
                    <button class="btn btn-outline btn-sm" onclick="State.taskId='${t.id}'; State.stage=3; CaseArchive.switchTab('tab-task'); MissionView.render(); MissionLogic.connectWebSocket('${t.id}')">Open</button>
                </td>
            </tr>
        `).join('');

        this.renderPagination(total, pag);
        lucide.createIcons({ props: { query: '#history-table-body' } });
    },

    renderGroupedTable(tasks, head, body, pag) {
        head.innerHTML = `
            <tr>
                <th>Test Case</th>
                <th style="width:120px">Project</th>
                <th style="width:100px">Total Runs</th>
                <th style="width:120px">Pass Rate</th>
                <th style="width:140px">Last Run</th>
                <th style="width:180px">Actions</th>
            </tr>`;

        // Group by case_id
        const groups = {};
        tasks.forEach(t => {
            const key = t.case_id || 'legacy';
            if (!groups[key]) {
                groups[key] = {
                    id: key,
                    name: t.case_name || 'Manual AI Mission',
                    group: t.group,
                    runs: [],
                    last_at: t.created_at
                };
            }
            groups[key].runs.push(t);
            if (new Date(t.created_at) > new Date(groups[key].last_at)) {
                groups[key].last_at = t.created_at;
            }
        });

        const sortedGroups = Object.values(groups).sort((a, b) => new Date(b.last_at) - new Date(a.last_at));
        const total = sortedGroups.length;
        
        if (total === 0) {
            body.innerHTML = `<tr><td colspan="6" style="text-align:center; padding:60px; color:var(--text-muted)">No test cases found.</td></tr>`;
            if (pag) pag.innerHTML = '';
            return;
        }

        const totalPages = Math.ceil(total / this.pageSize) || 1;
        const start = (this.page - 1) * this.pageSize;
        const end = Math.min(start + this.pageSize, total);
        const pageData = sortedGroups.slice(start, start + this.pageSize);

        body.innerHTML = pageData.map(g => {
            const passed = g.runs.filter(r => r.status === 'completed' || r.status === 'achieved').length;
            const rate = Math.round((passed / g.runs.length) * 100);
            return `
                <tr>
                    <td><div style="font-weight:700">${g.name}</div></td>
                    <td><span class="badge" style="background:#f1f5f9; color:#475569">${g.group}</span></td>
                    <td style="font-weight:600; text-align:center">${g.runs.length}</td>
                    <td>
                        <div style="display:flex; align-items:center; gap:8px">
                            <div class="progress-mini" style="flex:1; height:6px; background:#e2e8f0; border-radius:3px; overflow:hidden">
                                <div style="width:${rate}%; height:100%; background:${rate > 80 ? 'var(--success)' : (rate > 50 ? 'var(--orange)' : 'var(--danger)')}"></div>
                            </div>
                            <span style="font-size:12px; font-weight:700; min-width:32px">${rate}%</span>
                        </div>
                    </td>
                    <td style="font-size:12px; color:var(--text-secondary)">${new Date(g.last_at).toLocaleDateString()}</td>
                    <td>
                        <div style="display:flex; gap:8px">
                            <button class="btn btn-outline btn-sm" onclick="HistoryTab.viewRuns('${g.id}')">Runs</button>
                            <button class="btn btn-blue btn-sm" onclick="HistoryTab.viewDetails('${g.id}')">Details</button>
                            <button class="btn btn-red-outline btn-icon-only" title="Clear History" onclick="HistoryTab.deleteHistory('${g.id}')">
                                <i data-lucide="trash-2"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
        }).join('');

        this.renderPagination(total, pag);
        lucide.createIcons({ props: { query: '#history-table-body' } });
    },

    async deleteHistory(caseId) {
        if (!confirm('Are you sure you want to delete ALL execution history for this test case? This cannot be undone.')) return;
        
        try {
            await Auth.fetch(`/history/case/${caseId}`, { method: 'DELETE' });
            UI.toast('History cleared successfully', 'success');
            this.load();
        } catch (e) {
            UI.toast('Failed to clear history: ' + e.message, 'error');
        }
    },

    async viewRuns(caseId) {
        if (caseId === 'legacy') {
            UI.toast('Legacy runs cannot be viewed as a group.', 'warning');
            return;
        }
        // Reuse CaseArchive.viewReports if available, otherwise implement here
        if (window.CaseArchive && typeof window.CaseArchive.viewReports === 'function') {
            window.CaseArchive.viewReports(caseId);
        } else {
            UI.toast('Library module not loaded.', 'error');
        }
    },

    async viewDetails(caseId) {
        if (caseId === 'legacy') {
            UI.toast('Manual AI missions do not have fixed steps/code.', 'warning');
            return;
        }
        
        try {
            const c = await (await Auth.fetch(`/cases`)).json().then(data => data.find(x => x.id === caseId));
            if (!c) {
                UI.toast('Test case details not found.', 'error');
                return;
            }

            const steps = JSON.parse(c.steps_json);
            let activeTab = 'steps'; // 'steps' or 'code'

            const renderDetailsUI = () => {
                const content = `
                    <div style="width:800px; max-height:80vh; display:flex; flex-direction:column;">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px; border-bottom:1px solid var(--border); padding-bottom:12px">
                            <h3 style="margin:0">${c.name}</h3>
                            <div class="header-nav-tabs" style="height:32px; padding:2px; background:var(--background-alt); border-radius:6px; display:flex; border:1px solid var(--border)">
                                <button class="tab-link btn-xs ${activeTab === 'steps' ? 'active' : ''}" style="padding:0 12px; border:none; font-size:11px" onclick="document.getElementById('details-tab-steps').style.display='block'; document.getElementById('details-tab-code').style.display='none'; this.parentElement.querySelectorAll('.tab-link').forEach(b=>b.classList.remove('active')); this.classList.add('active');">Steps</button>
                                <button class="tab-link btn-xs ${activeTab === 'code' ? 'active' : ''}" style="padding:0 12px; border:none; font-size:11px" onclick="document.getElementById('details-tab-steps').style.display='none'; document.getElementById('details-tab-code').style.display='block'; this.parentElement.querySelectorAll('.tab-link').forEach(b=>b.classList.remove('active')); this.classList.add('active');">Python Code</button>
                            </div>
                        </div>
                        <div id="details-tab-steps" style="overflow-y:auto; flex:1; display:${activeTab === 'steps' ? 'block' : 'none'}">
                            <div class="assembly-line" style="background:transparent; padding:0">
                                ${steps.map((s, idx) => `
                                    <div class="assembly-step" style="margin-bottom:12px; background:var(--background-alt); border:1px solid var(--border)">
                                        <div class="step-num">${idx + 1}</div>
                                        <div class="step-content">
                                            <div class="step-title">${s.service}:${s.action}</div>
                                            <div class="step-params" style="font-size:11px; color:var(--text-muted); margin-top:4px">
                                                ${Object.entries(s.params || {}).map(([k,v]) => `<strong>${k}</strong>: ${v}`).join(', ')}
                                            </div>
                                        </div>
                                    </div>
                                `).join('')}
                            </div>
                        </div>
                        <div id="details-tab-code" style="overflow-y:auto; flex:1; display:${activeTab === 'code' ? 'none' : 'block'}">
                            <div id="details-code-container" style="height:100%">
                                <div class="spinner" style="margin:40px auto"></div>
                            </div>
                        </div>
                    </div>
                `;
                UI.modal(content);
                
                // Fetch real source code if tab is switched to code
                const codeTabBtn = document.querySelector('button[onclick*="details-tab-code"]');
                const originalOnClick = codeTabBtn.onclick;
                codeTabBtn.onclick = async (e) => {
                    originalOnClick.call(codeTabBtn, e);
                    const container = document.getElementById('details-code-container');
                    if (container.innerHTML.includes('spinner')) {
                        try {
                            const res = await Auth.fetch(`/cases/${caseId}/source`);
                            const data = await res.json();
                            if (data.source) {
                                container.innerHTML = `<pre class="code-editor" style="background:#0f172a; color:#f8fafc; padding:20px; border-radius:8px; font-family:var(--font-mono); font-size:12px; line-height:1.5; margin:0; white-space:pre-wrap; overflow-x:auto;">${data.source}</pre>`;
                            } else {
                                container.innerHTML = `<div style="padding:40px; text-align:center; color:var(--text-muted)">No source code available for this case.</div>`;
                            }
                        } catch (err) {
                            container.innerHTML = `<div style="padding:40px; text-align:center; color:var(--danger)">Failed to load source code.</div>`;
                        }
                    }
                };
            };

            renderDetailsUI();

        } catch (e) {
            UI.toast('Failed to load details: ' + e.message, 'error');
        }
    },

    generatePythonCode(steps, name) {
        let code = `def test_${name.toLowerCase().replace(/\\s+/g, '_')}():\n    # Test Case Logic\n`;
        steps.forEach(s => {
            const params = Object.entries(s.params || {}).map(([k,v]) => `${k}="${v}"`).join(', ');
            code += `    ${s.service}.${s.action}(${params})\n`;
        });
        return code;
    },

    renderPagination(total, pag) {
        const totalPages = Math.ceil(total / this.pageSize) || 1;
        const start = (this.page - 1) * this.pageSize;
        const end = Math.min(start + this.pageSize, total);

        pag.innerHTML = `
            <span class="page-info">Showing <strong>${start+1}-${end}</strong> of <strong>${total}</strong></span>
            <div style="display:flex; gap:8px">
                <button class="btn btn-outline btn-sm" onclick="HistoryTab.page--; HistoryTab.renderTable()" ${this.page===1?'disabled':''}>Prev</button>
                <button class="btn btn-outline btn-sm" onclick="HistoryTab.page++; HistoryTab.renderTable()" ${this.page===totalPages?'disabled':''}>Next</button>
            </div>
        `;
    },

    navigateToRunner() {
        document.querySelector('.side-btn[data-tab="tab-runners"]').click();
    },

    async reRun(taskId, caseId) {
        if (!caseId || caseId === 'legacy') {
            UI.toast('Cannot re-run legacy missions here. Use Mission Control.', 'warning');
            return;
        }
        window.RERUN_CASE_ID = caseId;
        document.querySelector('.side-btn[data-tab="tab-runners"]').click();
    }
};

window.HistoryTab = HistoryTab;
