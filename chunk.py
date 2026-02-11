from abc import ABC, abstractmethod
from typing import List


class Chunkenizer(ABC):
    
    @abstractmethod
    def split(self, document: str) -> List[str]:...
    

class CharacterSplitting(Chunkenizer):
    
    
    def __init__(self, chunk_size: int = 10, overlap: int = 3):
        self.chunk_size = chunk_size
        self.overlap = overlap
        
    
    def split(self, document: str) -> List[str]: 
        
        idx = 0
        chunks = []
        
        while True:
            
            chunks.append(document[idx:min([idx + self.chunk_size, len(document)])])
            
            if idx + self.chunk_size >= len(document):
                break
            
            idx += self.chunk_size - self.overlap
            
        
        return chunks
    
    
class RecursiveCharacterSplitting(Chunkenizer):
    
    
    def __init__(self, separators: List[str], depth_limit: int = 5, chunk_size = 30):
        self.separators = separators
        self.depth_limit = depth_limit
        self.chunk_size = chunk_size
        
    
    def split(self, document: str) -> List[str]:
        
        sep_generator = (sep for sep in self.separators)
        
        sep = next(sep_generator)
        chunks = self.split_by_sep(document, sep)
        for i in range(len(chunks)):
            if len(chunks[i]) > self.chunk_size:
                self.split_by_sep(chunks[i], next(sep_generator))
                
    
    
    @classmethod
    def split_by_sep(document: str, separator: str) -> List[str]:
        
        chunks = []
        idx = 0
        sep_idx = document.find(separator, idx, len(document))
            
        if sep_idx == -1:
            return [document]
        
        while True:
            chunks.append(document[idx, sep_idx])
            idx = sep_idx + len(separator)
            if idx > len(document):
                break
    
            sep_idx = document.find(separator, idx, len(document))
        
        return chunks