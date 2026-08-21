import axios from 'axios';

const api = axios.create({
    baseURL: '/api' // assuming proxy in dev, or same domain in prod
});

export const getNextPair = async (annotatorId) => {
    const response = await api.get('/pairs/next', { params: { annotator_id: annotatorId } });
    return response.data;
};

export const submitLabel = async (pairId, annotatorId, chosen) => {
    const response = await api.post('/labels', {
        pair_id: pairId,
        annotator_id: annotatorId,
        chosen
    });
    return response.data;
};

export const getAnalytics = async () => {
    const response = await api.get('/analytics');
    return response.data;
};
