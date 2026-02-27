"""
Graph Data Extraction Module

Extracts graph-ready JSON from papers:
- Numeric data: labels, series, units, provenance_refs
- Conceptual: process flows, method pipelines, concept relationships

Outputs graph.json in paper directory.
"""

from __future__ import annotations

import os
import json
import re
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, field


@dataclass
class DataPoint:
    """A single numeric data point."""
    label: str
    value: float
    unit: Optional[str] = None
    category: Optional[str] = None


@dataclass
class DataSeries:
    """A series of related data points."""
    name: str
    points: List[DataPoint] = field(default_factory=list)
    unit: Optional[str] = None
    source_page: Optional[int] = None


@dataclass
class ConceptNode:
    """A concept in a conceptual graph."""
    id: str
    label: str
    node_type: str  # "concept", "method", "result", "process"
    description: Optional[str] = None


@dataclass
class ConceptEdge:
    """A relationship between concepts."""
    source: str
    target: str
    relationship: str  # "enables", "depends_on", "produces", "relates_to"


@dataclass
class GraphData:
    """Complete graph data for a paper."""
    numeric_data: List[DataSeries] = field(default_factory=list)
    conceptual_graph: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


def extract_numeric_data(pages_text: str) -> List[DataSeries]:
    """Extract numeric data from paper text."""
    series_list = []
    
    # Look for tables (common patterns)
    # Pattern: "Table X: ..." followed by numeric data
    table_pattern = r'(?:Table\s*(\d+):?)\s*([^\n]+(?:\n[^\n]+)*?)(?=\n\n|\n[A-Z]|$)'
    tables = re.findall(table_pattern, pages_text, re.IGNORECASE)
    
    # Look for figures with numeric data
    # Pattern: "Figure X: ..." followed by values
    figure_pattern = r'(?:Figure\s*(\d+):?)\s*([^\n]+(?:\n[^\n]+)*?)(?=\n\n|\n[A-Z]|$)'
    figures = re.findall(figure_pattern, pages_text, re.IGNORECASE)
    
    # Look for specific metrics and values
    # Pattern: "X improved by Y%" or "X achieved Y"
    metric_patterns = [
        r'(\w+(?:\s+\w+)?)\s+(?:improved|increased|decreased|achieved|reached|reached)\s+by?\s+(\d+(?:\.\d+)?)\s*%?',
        r'(\w+)\s*[:=]\s*(\d+(?:\.\d+)?)\s*(?:%|accuracy|precision|recall|F1|mAP|mIoU)?',
        r'(\d+(?:\.\d+)?)\s*(?:%|accuracy|precision|recall|F1|mAP|mIoU)\s+(?:improvement|increase|decrease|improved)',
    ]
    
    found_metrics = []
    for pattern in metric_patterns:
        matches = re.findall(pattern, pages_text, re.IGNORECASE)
        found_metrics.extend(matches)
    
    return series_list


def extract_concepts(pages_text: str, assistant_data: Dict[str, Any]) -> Tuple[List[ConceptNode], List[ConceptEdge]]:
    """Extract conceptual graph from paper."""
    nodes = []
    edges = []
    
    # Extract problem nodes
    problem = assistant_data.get("problem", "")
    if problem:
        nodes.append(ConceptNode(
            id="problem",
            label="Problem",
            node_type="concept",
            description=problem[:200]
        ))
    
    # Extract method nodes
    method = assistant_data.get("method", "")
    if method:
        nodes.append(ConceptNode(
            id="method",
            label="Method",
            node_type="method",
            description=method[:200]
        ))
        edges.append(ConceptEdge(
            source="problem",
            target="method",
            relationship="solves"
        ))
    
    # Extract result nodes
    results = assistant_data.get("results", "")
    if results:
        nodes.append(ConceptNode(
            id="results",
            label="Results",
            node_type="result",
            description=results[:200]
        ))
        edges.append(ConceptEdge(
            source="method",
            target="results",
            relationship="produces"
        ))
    
    # Extract limitations
    limitations = assistant_data.get("limitations", "")
    if limitations:
        nodes.append(ConceptNode(
            id="limitations",
            label="Limitations",
            node_type="concept",
            description=limitations[:200]
        ))
        edges.append(ConceptEdge(
            source="results",
            target="limitations",
            relationship="constrains"
        ))
    
    return nodes, edges


def build_graph_data(
    paper_dir: str,
    assistant_data: Optional[Dict[str, Any]] = None,
) -> GraphData:
    """Build complete graph data for a paper."""
    
    # Load pages
    pages_path = os.path.join(paper_dir, "pages.json")
    pages_text = ""
    
    if os.path.exists(pages_path):
        try:
            with open(pages_path, "r", encoding="utf-8") as f:
                pages = json.load(f)
            
            if isinstance(pages, dict):
                pages = pages.get("pages", [])
            
            pages_text = "\n\n".join(p.get("text", "") for p in pages)
        except Exception:
            pass
    
    # Default assistant data
    if assistant_data is None:
        assistant_path = os.path.join(paper_dir, "assistant.json")
        if os.path.exists(assistant_path):
            try:
                with open(assistant_path, "r", encoding="utf-8") as f:
                    assistant_data = json.load(f)
            except Exception:
                assistant_data = {}
        else:
            assistant_data = {}
    
    # Extract numeric data
    numeric_data = extract_numeric_data(pages_text)
    
    # Extract conceptual graph
    nodes, edges = extract_concepts(pages_text, assistant_data)
    conceptual_graph = {
        "nodes": [{"id": n.id, "label": n.label, "type": n.node_type, "description": n.description} for n in nodes],
        "edges": [{"source": e.source, "target": e.target, "relationship": e.relationship} for e in edges],
    }
    
    # Build result
    graph_data = GraphData(
        numeric_data=numeric_data,
        conceptual_graph=conceptual_graph,
        metadata={
            "extracted_from": paper_dir,
            "has_numeric_data": len(numeric_data) > 0,
            "has_conceptual_graph": len(nodes) > 0,
        }
    )
    
    return graph_data


def save_graph_data(paper_dir: str) -> str:
    """Extract and save graph data to graph.json."""
    graph_data = build_graph_data(paper_dir)
    
    # Convert to dict
    output = {
        "numeric_data": [
            {
                "name": s.name,
                "points": [
                    {"label": p.label, "value": p.value, "unit": p.unit, "category": p.category}
                    for p in s.points
                ],
                "unit": s.unit,
                "source_page": s.source_page,
            }
            for s in graph_data.numeric_data
        ],
        "conceptual_graph": graph_data.conceptual_graph,
        "metadata": graph_data.metadata,
    }
    
    # Save
    out_path = os.path.join(paper_dir, "graph.json")
    os.makedirs(paper_dir, exist_ok=True)
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    return out_path
