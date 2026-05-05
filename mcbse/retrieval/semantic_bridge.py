"""
SemanticBridge — OpenCV ORB feature matching with histogram cross-check.

This is an independent image-similarity utility. It is bundled with MCBSE
because it was useful in the painting-matching application that motivated
the architecture, but it does not interact with the L1/L2/L3 channels and
is not part of the patent claim.
"""

import cv2
import numpy as np
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
import os
from pathlib import Path


@dataclass
class MatchResult:
    """A verified match between source and target images"""
    source_path: str
    target_path: str
    similarity_score: float
    method: str
    verified: bool = False


class SemanticBridge:
    """
    OpenCV-based image similarity matcher (ORB descriptors + Lowe ratio
    test, optional histogram cross-check). Independent of MCBSE channels.
    """
    
    def __init__(self, similarity_threshold: float = 0.85):
        self.threshold = similarity_threshold
        self.matcher = cv2.BFMatcher(cv2.NORM_HAMMING)
        self.orb = cv2.ORB_create(nfeatures=1000)
        
        # Cache for computed fingerprints
        self.fingerprint_cache: Dict[str, np.ndarray] = {}
    
    def compute_fingerprint(self, image_path: str) -> Optional[np.ndarray]:
        """
        Compute ORB feature fingerprint for image
        
        Uses frequency-domain features that resonate with MCBSE's
        channel-based processing
        """
        if image_path in self.fingerprint_cache:
            return self.fingerprint_cache[image_path]
        
        try:
            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                return None
            
            # Resize for consistency
            img = cv2.resize(img, (512, 512))
            
            # Compute ORB keypoints and descriptors
            keypoints, descriptors = self.orb.detectAndCompute(img, None)
            
            if descriptors is None:
                return None
            
            self.fingerprint_cache[image_path] = descriptors
            return descriptors
            
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return None
    
    def calculate_similarity(self, desc1: np.ndarray, desc2: np.ndarray) -> float:
        """
        Calculate similarity between two image fingerprints
        
        Returns cosine-like similarity score 0.0-1.0
        """
        if desc1 is None or desc2 is None:
            return 0.0
        
        # Match descriptors
        matches = self.matcher.knnMatch(desc1, desc2, k=2)
        
        # Apply Lowe's ratio test
        good_matches = []
        for match_pair in matches:
            if len(match_pair) == 2:
                m, n = match_pair
                if m.distance < 0.75 * n.distance:
                    good_matches.append(m)
        
        # Calculate similarity score
        if len(matches) == 0:
            return 0.0
        
        similarity = len(good_matches) / max(len(desc1), len(desc2))
        return min(1.0, similarity)
    
    def find_matches(
        self, 
        source_dir: str, 
        target_dir: str,
        extensions: List[str] = ['.jpg', '.jpeg', '.png']
    ) -> List[MatchResult]:
        """
        Find matches between source and target image directories
        
        Returns verified matches above similarity threshold
        """
        matches = []
        
        # Build file lists
        source_files = self._collect_images(source_dir, extensions)
        target_files = self._collect_images(target_dir, extensions)
        
        print(f"Scanning {len(source_files)} source files against {len(target_files)} targets")
        
        # Compute all fingerprints first
        source_fingerprints = {}
        for src in source_files:
            fp = self.compute_fingerprint(src)
            if fp is not None:
                source_fingerprints[src] = fp
        
        target_fingerprints = {}
        for tgt in target_files:
            fp = self.compute_fingerprint(tgt)
            if fp is not None:
                target_fingerprints[tgt] = fp
        
        # Find best matches
        for src_path, src_fp in source_fingerprints.items():
            best_match = None
            best_score = 0.0
            
            for tgt_path, tgt_fp in target_fingerprints.items():
                score = self.calculate_similarity(src_fp, tgt_fp)
                
                if score > best_score:
                    best_score = score
                    best_match = tgt_path
            
            if best_match and best_score >= self.threshold:
                matches.append(MatchResult(
                    source_path=src_path,
                    target_path=best_match,
                    similarity_score=best_score,
                    method='orb_similarity',
                    verified=True
                ))
        
        return matches
    
    def verify_match(self, result: MatchResult) -> bool:
        """
        Secondary verification using alternative method
        
        Vision-matching partnership: Math finds candidate,
        this provides cross-check
        """
        src_fp = self.compute_fingerprint(result.source_path)
        tgt_fp = self.compute_fingerprint(result.target_path)
        
        if src_fp is None or tgt_fp is None:
            return False
        
        # Use histogram comparison as secondary check
        try:
            src_img = cv2.imread(result.source_path)
            tgt_img = cv2.imread(result.target_path)
            
            if src_img is None or tgt_img is None:
                return False
            
            # Resize to same dimensions
            src_img = cv2.resize(src_img, (256, 256))
            tgt_img = cv2.resize(tgt_img, (256, 256))
            
            # Histogram comparison
            src_hist = cv2.calcHist([src_img], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
            tgt_hist = cv2.calcHist([tgt_img], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
            
            hist_score = cv2.compareHist(src_hist, tgt_hist, cv2.HISTCMP_CORREL)
            
            # Combined verification
            return hist_score > 0.7 and result.similarity_score > self.threshold
            
        except Exception as e:
            print(f"Verification error: {e}")
            return False
    
    def _collect_images(self, directory: str, extensions: List[str]) -> List[str]:
        """Collect all image files in directory"""
        images = []
        for ext in extensions:
            pattern = f"*{ext}"
            images.extend(Path(directory).glob(pattern))
            images.extend(Path(directory).glob(pattern.upper()))
        return [str(p) for p in images]
    
    def export_matches_csv(self, matches: List[MatchResult], output_path: str):
        """Export matches to CSV for downstream processing"""
        import csv
        
        with open(output_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['source_path', 'target_path', 'similarity', 'method', 'verified'])
            
            for match in matches:
                writer.writerow([
                    match.source_path,
                    match.target_path,
                    match.similarity_score,
                    match.method,
                    match.verified
                ])
        
        print(f"Exported {len(matches)} matches to {output_path}")
