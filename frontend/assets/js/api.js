// API Configuration
const API_BASE_URL = 'http://127.0.0.1:8000';

// API Utility Functions
const API = {
    // Auth endpoints
    auth: {
        register: async (username, email, password) => {
            const response = await fetch(`${API_BASE_URL}/auth/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, email, password })
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        login: async (username, password) => {
            const response = await fetch(`${API_BASE_URL}/auth/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        getProfile: async () => {
            const response = await fetch(`${API_BASE_URL}/auth/me`, {
                headers: { 'Authorization': `Bearer ${TokenManager.get()}` }
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        }
    },

    // Lecture endpoints
    lecture: {
        processYoutube: async (url) => {
            const response = await fetch(`${API_BASE_URL}/lecture/process-youtube`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url })
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        uploadFile: async (file) => {
            const formData = new FormData();
            formData.append('file', file);

            const response = await fetch(`${API_BASE_URL}/lecture/upload`, {
                method: 'POST',
                body: formData
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        getHistory: async () => {
            const response = await fetch(`${API_BASE_URL}/lecture/history`);
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        getById: async (id) => {
            const response = await fetch(`${API_BASE_URL}/lecture/${id}`);
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        generateFlashcards: async (id) => {
            const response = await fetch(`${API_BASE_URL}/lecture/${id}/flashcards`, {
                method: 'POST'
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        generateQuiz: async (id) => {
            const response = await fetch(`${API_BASE_URL}/lecture/${id}/quiz`, {
                method: 'POST'
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        deleteLecture: async (id) => {
            const response = await fetch(`${API_BASE_URL}/lecture/${id}`, {
                method: 'DELETE'
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        },

        renameLecture: async (id, title) => {
            const response = await fetch(`${API_BASE_URL}/lecture/${id}`, {
                method: 'PATCH',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title })
            });
            if (!response.ok) throw new Error(await response.text());
            return await response.json();
        }
    }
};

// Token management
const TokenManager = {
    get: () => localStorage.getItem('token'),
    set: (token) => localStorage.setItem('token', token),
    remove: () => localStorage.removeItem('token'),
    isLoggedIn: () => !!localStorage.getItem('token')
};

// Loading state helper
const LoadingUI = {
    show: (message = 'Loading...') => {
        const existing = document.getElementById('global-loading');
        if (existing) existing.remove();

        const loader = document.createElement('div');
        loader.id = 'global-loading';
        loader.innerHTML = `
            <div style="position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.7); display: flex; align-items: center; justify-content: center; z-index: 9999;">
                <div style="background: white; padding: 2rem 3rem; border-radius: 12px; text-align: center;">
                    <div class="spinner" style="width: 50px; height: 50px; border: 4px solid #f3f3f3; border-top: 4px solid #0d9488; border-radius: 50%; animation: spin 1s linear infinite; margin: 0 auto 1rem;"></div>
                    <p style="font-size: 1.1rem; color: #1e293b; margin: 0;">${message}</p>
                </div>
            </div>
        `;
        document.body.appendChild(loader);

        // Add animation
        if (!document.getElementById('spinner-style')) {
            const style = document.createElement('style');
            style.id = 'spinner-style';
            style.textContent = `
                @keyframes spin {
                    0% { transform: rotate(0deg); }
                    100% { transform: rotate(360deg); }
                }
            `;
            document.head.appendChild(style);
        }
    },

    hide: () => {
        const loader = document.getElementById('global-loading');
        if (loader) loader.remove();
    }
};

// Error handling
const showError = (message) => {
    alert('Error: ' + message);
};

const showSuccess = (message) => {
    alert('Success: ' + message);
};
