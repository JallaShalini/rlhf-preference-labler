import { LABELS } from '../utils/constants';

const LabelActions = ({ onSelect, disabled }) => {
    return (
        <div className="label-actions">
            <button disabled={disabled} onClick={() => onSelect(LABELS.A)}>A is Better (A)</button>
            <button disabled={disabled} onClick={() => onSelect(LABELS.B)}>B is Better (B)</button>
            <button disabled={disabled} onClick={() => onSelect(LABELS.TIE)}>Tie (T)</button>
            <button disabled={disabled} onClick={() => onSelect(LABELS.SKIP)}>Skip (S)</button>
        </div>
    );
};
export default LabelActions;
