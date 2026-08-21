import { useState, useCallback, useEffect } from 'react';
import { getNextPair, submitLabel } from '../api/client';
import { useAnnotator } from '../context/AnnotatorContext';

export const useLabelingPair = () => {
    const { annotatorId } = useAnnotator();
    const [pair, setPair] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const [submitting, setSubmitting] = useState(false);

    const fetchNextPair = useCallback(async () => {
        setLoading(true);
        setError('');
        try {
            const nextPair = await getNextPair(annotatorId);
            setPair(nextPair);
        } catch (err) {
            if (err.response && err.response.status === 404) {
                setPair(null);
            } else {
                setError('Failed to fetch the next pair');
            }
        } finally {
            setLoading(false);
        }
    }, [annotatorId]);

    const handleLabelSubmit = async (chosen) => {
        if (!pair || submitting) return;
        setSubmitting(true);
        try {
            await submitLabel(pair.id, annotatorId, chosen);
            await fetchNextPair();
        } catch (err) {
            setError('Failed to submit label');
        } finally {
            setSubmitting(false);
        }
    };

    useEffect(() => {
        fetchNextPair();
    }, [fetchNextPair]);

    return { pair, loading, error, submitting, handleLabelSubmit };
};
