const ResponseCard = ({ title, responseText }) => {
    return (
        <div className="response-card">
            <h4>{title}</h4>
            <div className="response-text">{responseText}</div>
        </div>
    );
};
export default ResponseCard;
