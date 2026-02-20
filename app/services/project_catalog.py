from typing import Dict, List

class ProjectCatalog:
    def __init__(self) -> None:
        self._projects: Dict[str, Dict[str, List[str]]] = {
            "project-a": {
                "frontend": ["React", "TypeScript"],
                "backend": ["C#", ".NET 8"],
            },
            "project-b": {
                "frontend": ["Vue", "TypeScript"],
                "backend": ["Node", "JavaScript"],
            },
            "project-c": {
                "frontend": ["Angular", "TypeScript"],
                "backend": ["Python", "Django"],
            },
            "project-d": {
                "frontend": ["React", "TypeScript"],
                "backend": ["C#", ".NET 8"],
            }
        }

    def get_tech_stack(self, project_name: str) -> Dict[str, List[str]]:
        return self._projects.get(project_name.lower(), {})