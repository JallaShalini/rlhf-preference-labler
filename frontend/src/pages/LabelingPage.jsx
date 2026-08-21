import { useLabelingPair } from '../hooks/useLabelingPair';
import { useKeyboardShortcuts } from '../hooks/useKeyboardShortcuts';
import PromptCard from '../components/PromptCard';
import ResponseCard from '../components/ResponseCard';
import LabelActions from '../components/LabelActions';
import LoadingState from '../components/LoadingState';
import ErrorMessage from '../components/ErrorMessage';
import { LABELS } from '../utils/constants';

const LabelingPage = () => {
    const { pair, loading, error, submitting, handleLabelSubmit } = useLabelingPair();

    useKeyboardShortcuts({
        'a': () => handleLabelSubmit(LABELS.A),
        'b': () => handleLabelSubmit(LABELS.B),
        't': () => handleLabelSubmit(LABELS.TIE),
        's': () => handleLabelSubmit(LABELS.SKIP),
    }, !pair || submitting);

    if (loading) return <LoadingState />;
    if (error) return <ErrorMessage message={error} />;
    if (!pair) return <div className="no-pairs">No more pairs available!</div>;

    return (
        <div className="labeling-page">
            <PromptCard prompt={pair.prompt} />
            <div className="responses-container">
                <ResponseCard title="Response A" responseText={pair.response_a} />
                <ResponseCard title="Response B" responseText={pair.response_b} />
            </div>
            <LabelActions onSelect={handleLabelSubmit} disabled={submitting} />
        </div>
    );
};

export default LabelingPage;
