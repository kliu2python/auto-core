const TestRunsTab = {
    page: 1,
    pageSize: 15,
    runs: [],
    filterProject: '',
    refreshTimer: null,

    async load() {
        const container = document.getElementById('tab-test-runs');
        if (!container) return;

        container.innerHTML = `
            <div class="table-header-row">
                <div class="header-title-box"><i data-lucide="list-checks"></i><h2>Test Case Execution Dashboard</h2></div>
                <div style="margin-left:auto; display:flex; gap:12px; align-items:center;">
                    <select id="test-run-project-filter" class="btn-outline btn-sm" style="min-width:140px;" onchange="TestRunsTab.setFilter(this.value)">
                        <option value="">All Projects</option>
                    </select>
                    <button class="btn btn-blue btn-header" onclick="TestRunsTab.load()">
                        <i data-lucide="refresh-cw"></i> Refresh
                    </button>
                </div>
            </div>
            
            <div id="test-runs-table-container" class="card" style="padding:0; overflow:hidden; margin-top:20px">
                <table>
                    <thead>
                        <tr>
                            <th>Execution ID</th>
                            <th>Test Case</th>
                            <th>Status</th>
                            <th>Project</th>
                            <th>Started At</th>
                            <th>Duration</th>
                            <th style="width:150px">Actions</th>
                        </tr>
                    </thead>
                    <tbody id="test-runs-table-body">
                        <tr><td colspan="7" style="text-align:center; padding:60px;"><div class="spinner"></div></td></tr>
                    </tbody>
                </table>
            </div>
            <div class="pagination" id="test-runs-pagination"></div>
        `;

        await Promise.all([this.loadRuns(), this.loadProjects()]);
        this.renderTable();
        lucide.createIcons({ props: { query: '#tab-test-runs' } });
        if (this.refreshTimer) clearInterval(this.refreshTimer);
        this.refreshTimer = setInterval(async () => {
            if (!document.getElementById('tab-test-runs')?.classList.contains('active')) return;
            await this.loadRuns();
            this.renderTable();
        }, 5000);
    },

    async loadRuns() {
        try {
            const res = await Auth.fetch('/test-runs');
            this.runs = await res.json();
        } catch (e) {
            console.error("Failed to load test runs", e);
            UI.toast("Failed to load test runs", "error");
        }
    },

    async loadProjects() {
        try {
            const res = await Auth.fetch('/projects');
            const projects = await res.json();
            const sel = document.getElementById('test-run-project-filter');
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
        const body = document.getElementById('test-runs-table-body');
        const pag = document.getElementById('test-runs-pagination');
        if (!body) return;

        let filtered = this.runs;
        if (this.filterProject) {
            filtered = filtered.filter(r => r.group === this.filterProject);
        }
        
        const total = filtered.length;
        if (total === 0) {
            body.innerHTML = `<tr><td colspan="7" style="text-align:center; padding:60px; color:var(--text-muted)">No test runs found.</td></tr>`;
            if (pag) pag.innerHTML = '';
            return;
        }

        const totalPages = Math.ceil(total / this.pageSize) || 1;
        const start = (this.page - 1) * this.pageSize;
        const end = Math.min(start + this.pageSize, total);
        const pageData = filtered.slice(start, start + this.pageSize);

        body.innerHTML = pageData.map(r => {
            const duration = r.finished_at ? Math.round((new Date(r.finished_at) - new Date(r.started_at)) / 1000) + 's' : '-';
            const statusClass = `status-${r.status}`;
            const isActive = ['pending', 'running'].includes(r.status);
            
            return `
                <tr>
                    <td><code style="font-size:11px; color:var(--primary)">${r.id}</code></td>
                    <td><div style="font-weight:700">${r.case_name}</div><div style="font-size:10px; color:var(--text-muted)">${r.url}</div></td>
                    <td><span class="status-pill ${statusClass}">${r.status.toUpperCase()}</span></td>
                    <td><span class="badge" style="background:#f1f5f9; color:#475569">${r.group || 'Global'}</span></td>
                    <td style="font-size:12px; color:var(--text-secondary)">${new Date(r.created_at).toLocaleString()}</td>
                    <td style="font-weight:600">${duration}</td>
                    <td>
                        <div style="display:flex; gap:8px">
                            <button class="btn btn-outline btn-icon-only" title="View details" onclick="TestRunsTab.viewDetails('${r.id}')">
                                <i data-lucide="info"></i>
                            </button>
                            ${r.report_url ? `<a href="${r.report_url}" target="_blank" class="btn btn-blue btn-icon-only" title="Open report"><i data-lucide="external-link"></i></a>` : ''}
                            <button class="btn btn-red-outline btn-icon-only" title="${isActive ? 'Cannot delete active run' : 'Delete'}" onclick="TestRunsTab.deleteRun('${r.id}')" ${isActive ? 'disabled' : ''}>
                                <i data-lucide="trash-2"></i>
                            </button>
                        </div>
                    </td>
                </tr>
            `;
        }).join('');

        this.renderPagination(total, pag);
        lucide.createIcons({ props: { query: '#test-runs-table-body' } });
    },

    renderPagination(total, pag) {
        const totalPages = Math.ceil(total / this.pageSize) || 1;
        const start = (this.page - 1) * this.pageSize;
        const end = Math.min(start + this.pageSize, total);

        pag.innerHTML = `
            <span class="page-info">Showing <strong>${start+1}-${end}</strong> of <strong>${total}</strong></span>
            <div style="display:flex; gap:8px">
                <button class="btn btn-outline btn-sm" onclick="TestRunsTab.page--; TestRunsTab.renderTable()" ${this.page===1?'disabled':''}>Prev</button>
                <button class="btn btn-outline btn-sm" onclick="TestRunsTab.page++; TestRunsTab.renderTable()" ${this.page===totalPages?'disabled':''}>Next</button>
            </div>
        `;
    },

    async viewDetails(runId) {
        try {
            const res = await Auth.fetch(`/test-runs/${runId}`);
            const r = await res.json();
            
            let content = `
                <div style="width:600px; padding:10px">
                    <h3 style="margin-bottom:20px; display:flex; align-items:center; gap:10px">
                        <i data-lucide="info"></i> Run Details: ${runId}
                    </h3>
                    <div class="card" style="background:var(--background-alt); margin-bottom:20px">
                        <div style="display:grid; grid-template-columns: 1fr 1fr; gap:15px">
                            <div><strong>Test Case:</strong> ${r.case_name}</div>
                            <div><strong>Status:</strong> <span class="status-pill status-${r.status}">${r.status}</span></div>
                            <div><strong>Started:</strong> ${r.started_at ? new Date(r.started_at).toLocaleString() : 'N/A'}</div>
                            <div><strong>Finished:</strong> ${r.finished_at ? new Date(r.finished_at).toLocaleString() : 'N/A'}</div>
                            <div><strong>Report:</strong> ${r.report_url ? `<a href="${r.report_url}" target="_blank">Open Allure</a>` : 'N/A'}</div>
                        </div>
                    </div>
            `;

            if (r.failure_reason) {
                content += `
                    <div style="margin-top:20px">
                        <h4 style="color:var(--danger); margin-bottom:10px">Failure Reason / Logs</h4>
                        <pre style="background:#1e293b; color:#f8fafc; padding:15px; border-radius:6px; font-size:11px; overflow-x:auto; white-space:pre-wrap; max-height:300px">${r.failure_reason}</pre>
                    </div>
                `;
            }

            content += `</div>`;
            UI.modal(content);
            lucide.createIcons();
        } catch (e) {
            UI.toast("Failed to load run details", "error");
        }
    },

    async deleteRun(runId) {
        UI.confirm(`Delete test run ${runId}? This will remove its report files.`, async () => {
            try {
                const res = await Auth.fetch(`/test-runs/${runId}`, { method: 'DELETE' });
                const data = await res.json().catch(() => ({}));
                if (!res.ok) throw new Error(data.detail || 'Failed to delete test run');

                UI.toast('Test run deleted', 'success');
                this.runs = this.runs.filter(r => r.id !== runId);
                const filteredCount = this.filterProject
                    ? this.runs.filter(r => r.group === this.filterProject).length
                    : this.runs.length;
                const totalPages = Math.ceil(filteredCount / this.pageSize) || 1;
                if (this.page > totalPages) this.page = totalPages;
                this.renderTable();
            } catch (e) {
                UI.toast(e.message, 'error');
            }
        });
    }
};

window.TestRunsTab = TestRunsTab;
