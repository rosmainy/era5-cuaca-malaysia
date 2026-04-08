import json
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

# Setup logging according to standards
logger = logging.getLogger("distill_memory")
if not logger.handlers:
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

class AAAKCompressor:
    """Atomic-Associative-Archive-Knowledge (AAAK) Compression Logic.
    
    Transforms raw traces into dense, semantic blocks for long-term vault storage.
    """
    @staticmethod
    def compress(traces: List[Dict[str, Any]]) -> str:
        if not traces:
            return ""
        
        blocks = []
        for i, trace in enumerate(traces, 1):
            timestamp = trace.get('timestamp', datetime.now().isoformat())
            task = trace.get('task', 'N/A')
            raw_trace = trace.get('trace', {})
            
            # Atomic: Core action/intent
            intent = raw_trace.get('intent', 'Unknown Intent')
            
            # Associative: Links to other entities/files/sessions
            links = raw_trace.get('links', [])
            
            # Archive: Metadata teknikal (logs, tools used)
            archive = raw_trace.get('archive', 'No technical metadata.')
            
            # Knowledge: Hasil/Pengajaran utama
            outcome = raw_trace.get('outcome', 'No outcome recorded.')
            
            block = (
                f"### [AAAK-{timestamp.split('T')[0]}-{i:03d}]\n"
                f"- **Atomic:** {intent}\n"
                f"- **Associative:** {', '.join(links) if links else 'None'}\n"
                f"- **Archive:** {archive}\n"
                f"- **Knowledge:** {outcome}\n"
            )
            blocks.append(block)
            
        return "\n".join(blocks)

def distill_memory(
    input_path: Path = Path(".junie/memory/reasoning_trace.json"),
    output_dir: Path = Path("knowledge/00-inbox")
) -> bool:
    """Extract episodic memory from JSON to Markdown distilled traces.

    Args:
        input_path: Path to the reasoning trace JSON file.
        output_dir: Directory where the distilled Markdown file will be saved.

    Returns:
        bool: True if distillation was successful, False otherwise.
    """
    try:
        # 1. Read the trace file safely
        if not input_path.exists():
            logger.warning(f"Input file {input_path} does not exist. Skipping.")
            return False

        with open(input_path, "r", encoding="utf-8") as f:
            try:
                traces: List[Dict[str, Any]] = json.load(f)
            except json.JSONDecodeError:
                logger.error(f"Failed to decode JSON from {input_path}. File might be corrupted.")
                return False

        # 2. Logic: Only distill if traces are not empty
        if not traces:
            logger.info("No reasoning traces found to distill.")
            return True

        # 3. Create output directory if it doesn't exist
        output_dir.mkdir(parents=True, exist_ok=True)

        # 4. Prepare distilled Markdown filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = output_dir / f"distilled_memory_{timestamp}.md"

        # 5. Build Markdown content with YAML frontmatter
        markdown_lines = [
            "---",
            f"date: {datetime.now().isoformat()}",
            "type: distilled-memory",
            "compression: AAAK-v1",
            "status: processed",
            "---",
            "\n# Distilled Reasoning Traces (AAAK Compressed)\n",
            f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
            "## Compressed Knowledge Blocks\n"
        ]

        aaak_content = AAAKCompressor.compress(traces)
        markdown_lines.append(aaak_content)

        # 6. Write distilled file
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(markdown_lines))
        
        logger.info(f"Successfully distilled {len(traces)} traces to {output_path}")

        # 7. Post-extraction: Reset the JSON file to empty array
        with open(input_path, "w", encoding="utf-8") as f:
            json.dump([], f)
        
        logger.info(f"Reset {input_path} to empty state.")
        return True

    except Exception as e:
        logger.exception(f"Disaster Failure during memory distillation: {str(e)}")
        return False

if __name__ == "__main__":
    distill_memory()
