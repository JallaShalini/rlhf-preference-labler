import { Link } from 'react-router-dom';

const Header = () => {
    return (
        <header className="header">
            <div className="header-logo">RLHF Preference Labeler</div>
            <nav className="header-nav">
                <Link to="/">Labeling</Link>
                <Link to="/analytics">Analytics</Link>
            </nav>
        </header>
    );
};

export default Header;
