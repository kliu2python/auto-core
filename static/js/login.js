const Login = {
    async authenticate() {
        const user = document.getElementById('username').value;
        const pass = document.getElementById('password').value;
        
        if (!user || !pass) {
            this.showError("Please enter both username and password");
            return;
        }

        const btn = document.getElementById('loginBtn');
        btn.disabled = true;
        btn.innerText = "AUTHENTICATING...";

        try {
            const fd = new FormData();
            fd.append('username', user);
            fd.append('password', pass);

            const res = await fetch('/token', {
                method: 'POST',
                body: fd
            });

            if (res.ok) {
                const data = await res.json();
                localStorage.setItem('token', data.access_token);
                localStorage.setItem('role', data.role);
                localStorage.setItem('username', user);
                window.location.href = "/";
            } else {
                const data = await res.json();
                this.showError(data.detail || "Authentication failed");
            }
        } catch (err) {
            this.showError("Network error. Please try again.");
        } finally {
            btn.disabled = false;
            btn.innerText = "AUTHENTICATE";
        }
    },

    showError(msg) {
        const errorMsg = document.getElementById('error-msg');
        errorMsg.innerText = msg;
        errorMsg.style.display = 'block';
    }
};

window.onload = () => {
    // If already has token, check if valid or just redirect to home
    if (localStorage.getItem('token')) {
        window.location.href = "/";
    }

    document.getElementById('loginBtn').onclick = () => Login.authenticate();
    
    // Allow Enter key
    document.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') Login.authenticate();
    });
};
