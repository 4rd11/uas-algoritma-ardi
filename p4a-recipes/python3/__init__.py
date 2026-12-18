from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pythonforandroid

core_recipe_path = (
    Path(pythonforandroid.__file__).parent / "recipes" / "python3" / "__init__.py"
)
spec = spec_from_file_location(
    "pythonforandroid.recipes._core_python3", core_recipe_path
)
core_recipe = module_from_spec(spec)
spec.loader.exec_module(core_recipe)


class AndroidPython3Recipe(core_recipe.Python3Recipe):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configure_args = tuple(self.configure_args) + ("py_cv_module_grp=n/a",)


recipe = AndroidPython3Recipe()
