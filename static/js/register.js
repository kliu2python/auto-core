const UI = {
    toast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        if (!container) return;
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `<span>${message}</span>`;
        container.appendChild(toast);
        setTimeout(() => { toast.style.opacity = '0'; setTimeout(() => toast.remove(), 500); }, 4000);
    }
};

const Register = {
    selectedGroups: new Map(), // id -> name

    async init() {
        await this.loadGroups();
        document.getElementById('group-select').onchange = (e) => this.addGroup(e.target);
        document.getElementById('registerBtn').onclick = () => this.signup();
        
        document.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.signup();
        });
    },

    async loadGroups() {
        try {
            const res = await fetch('/groups/list');
            if (res.ok) {
                const groups = await res.json();
                const select = document.getElementById('group-select');
                const validGroups = groups.filter(g => {
                    const nameLower = g.name.toLowerCase();
                    return nameLower !== 'global' && nameLower !== 'default';
                });

                if (validGroups.length === 0) {
                    const opt = select.querySelector('option');
                    opt.textContent = "NO GROUPS AVAILABLE";
                    select.disabled = true;
                } else {
                    validGroups.forEach(g => {
                        const opt = document.createElement('option');
                        opt.value = g.id;
                        opt.textContent = g.name;
                        select.appendChild(opt);
                    });
                }
            }
        } catch (err) {
            console.error("Failed to load groups", err);
        }
    },

    addGroup(select) {
        const id = select.value;
        const name = select.options[select.selectedIndex].text;
        
        if (id && !this.selectedGroups.has(id)) {
            this.selectedGroups.set(id, name);
            this.renderTags();
        }
        select.value = ""; // Reset dropdown
    },

    removeGroup(id) {
        this.selectedGroups.delete(id);
        this.renderTags();
    },

    renderTags() {
        const container = document.getElementById('selected-groups-tags');
        container.innerHTML = "";
        this.selectedGroups.forEach((name, id) => {
            const tag = document.createElement('span');
            tag.className = "badge badge-blue";
            tag.style.cursor = "default";
            tag.innerHTML = `${name} <span style="margin-left: 8px; cursor: pointer; font-weight: bold;" onclick="Register.removeGroup('${id}')">&times;</span>`;
            container.appendChild(tag);
        });
    },

    async signup() {
        const user = document.getElementById('username').value;
        const pass = document.getElementById('password').value;
        const confirmPass = document.getElementById('confirm-password').value;
        const groupIds = Array.from(this.selectedGroups.keys()).map(id => parseInt(id));
        
        if (!user || !pass || !confirmPass) {
            this.showError("All fields are required");
            return;
        }

        if (pass !== confirmPass) {
            this.showError("Passwords do not match");
            return;
        }

        const btn = document.getElementById('registerBtn');
        btn.disabled = true;
        btn.innerText = "REGISTERING...";

        try {
            const res = await fetch('/register', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    u: user, 
                    p: pass, 
                    g_ids: groupIds 
                })
            });

            if (res.ok) {
                UI.toast("Registration successful! Redirecting...", "success");
                setTimeout(() => {
                    window.location.href = "/static/login.html";
                }, 800);
            } else {
                const data = await res.json();
                this.showError(data.detail || "Registration failed. Username might be taken.");
            }
        } catch (err) {
            this.showError("Network error. Please try again.");
        } finally {
            btn.disabled = false;
            btn.innerText = "REGISTER ACCOUNT";
        }
    },

    showError(msg) {
        const errorMsg = document.getElementById('error-msg');
        errorMsg.innerText = msg;
        errorMsg.style.display = 'block';
    }
};

window.onload = () => Register.init();
