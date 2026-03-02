const API_URL = 'http://localhost:8000/api';

export const getVideoInfo = async (url: string) => {
    const response = await fetch(`${API_URL}/info`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url }),
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Bir hata oluştu');
    }

    return response.json();
};

export const downloadMedia = async (url: string, type: 'mp4' | 'mp3') => {
    const response = await fetch(`${API_URL}/download?type=${type}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url }),
    });

    if (!response.ok) {
        throw new Error('İndirme başlatılamadı');
    }

    const blob = await response.blob();
    const downloadUrl = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = downloadUrl;
    a.download = `reelsave_${Date.now()}.${type === 'mp4' ? 'mp4' : 'mp3'}`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(downloadUrl);
};
