import mujoco
import mujoco.viewer

import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path("assets/so_101.xml")
data  = mujoco.MjData(model)

# fire up the viewer (non-blocking; closes when window is closed)
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():        # keep window responsive
        mujoco.mj_step(model, data)   # (optional) step sim
        viewer.sync()
