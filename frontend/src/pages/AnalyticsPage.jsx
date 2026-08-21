import { useEffect, useState } from 'react';
import { getAnalytics } from '../api/client';
import LoadingState from '../components/LoadingState';
import ErrorMessage from '../components/ErrorMessage';

const AnalyticsPage = () => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        const fetchData = async () => {
            try {
                const result = await getAnalytics();
                setData(result);
            } catch (err) {
                setError('Failed to load analytics.');
            } finally {
                setLoading(false);
            }
        };
        fetchData();
    }, []);

    if (loading) return <LoadingState />;
    if (error) return <ErrorMessage message={error} />;
    if (!data) return null;

    return (
        <div className="analytics-page">
            <h2>Analytics Dashboard</h2>
            <div className="analytics-card">
                <h3>Summary</h3>
                <p>Total Labels: {data.total_labels}</p>
                <p>Inter-Rater Agreement: {(data.agreement_rate * 100).toFixed(1)}%</p>
            </div>
            <div className="analytics-card">
                <h3>Label Distribution</h3>
                <ul>
                    <li>A: {data.label_distribution.A}</li>
                    <li>B: {data.label_distribution.B}</li>
                    <li>Tie: {data.label_distribution.tie}</li>
                    <li>Skip: {data.label_distribution.skip}</li>
                </ul>
            </div>
        </div>
    );
};

export default AnalyticsPage;
