import { useEffect } from 'react';

export const useKeyboardShortcuts = (handlers, disabled) => {
    useEffect(() => {
        const handleKeyDown = (e) => {
            if (disabled) return;
            const key = e.key.toLowerCase();
            if (handlers[key]) {
                handlers[key]();
            }
        };
        window.addEventListener('keydown', handleKeyDown);
        return () => window.removeEventListener('keydown', handleKeyDown);
    }, [handlers, disabled]);
};
