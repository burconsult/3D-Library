# Background Blender with bpy

Use a background process to inspect a saved file or regenerate a scene. An open editor can contain newer unsaved changes. If those matter, work from its current state through an available authorized interface or obtain a fresh snapshot. Keep original files intact.

## Try it

Confirm which Blender binary and Python environment run the job. This local smoke test reads the factory scene.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 \
  --python-expr 'import bpy; s = bpy.context.scene; print(bpy.app.version_string, s.name, s.frame_current, sorted(o.name for o in s.objects))'
```

To inspect a saved copy, insert its quoted absolute path before `--python-exit-code`. Blender processes arguments in order. Disabling automatic script execution can affect drivers. Record any resulting evaluation differences. It still runs Python you explicitly supply, so review scripts before running them.

For edits, identify objects by collection and exact name. Inspect shared meshes and materials before changing them. Prefer the data API in background mode. When an operator needs selection, active object or a particular mode, establish that context and test `poll()`. Confirm the operator finished successfully. For measurements after modifiers, obtain the evaluated object from the dependency graph. Release temporary meshes with `to_mesh_clear()` on their owner.

## Check

Read the exit status and inspect the expected output. Reopen the new file in a fresh process. Compare changed dimensions and unchanged neighbouring objects. For a repeatable generator, run it again and check for duplicate objects and materials.

[Blender argument order](https://docs.blender.org/manual/en/5.1/advanced/command_line/arguments.html) · [Operator context](https://docs.blender.org/api/current/bpy.ops.html) · [Evaluated meshes](https://docs.blender.org/api/current/bpy.types.Object.html)
