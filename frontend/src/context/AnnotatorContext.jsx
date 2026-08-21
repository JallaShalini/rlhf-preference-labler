import React, { createContext, useState, useContext } from 'react';

const AnnotatorContext = createContext();

export const AnnotatorProvider = ({ children }) => {
    const [annotatorId, setAnnotatorId] = useState('annotator_1');

    return (
        <AnnotatorContext.Provider value={{ annotatorId, setAnnotatorId }}>
            {children}
        </AnnotatorContext.Provider>
    );
};

export const useAnnotator = () => useContext(AnnotatorContext);
