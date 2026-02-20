from typing import Optional
from services.project_catalog import ProjectCatalog

_catalog: Optional[ProjectCatalog] = None

def get_project_technologies(project_name: str) -> str:
    """
    Retrieve the list of technologies used in a given project.
    Returns a human-readable summary grouped by layer.
    """
    global _catalog
    if _catalog is None:
        _catalog = ProjectCatalog()

    tech = _catalog.get_tech_stack(project_name)
    if not tech:
        return f"No technology information found for project '{project_name}'."

    lines = [f"Technology stack for {project_name}:"]
    for layer, items in tech.items():
        lines.append(f"- {layer.capitalize()}: {', '.join(items)}")

    return "\n".join(lines)