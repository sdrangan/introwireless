"""The lab, step by step. Run it in this folder, and don't change it:

    python lab_build.py --list                      # the steps
    python lab_build.py --through read_check        # up to one step
    python lab_build.py                             # all of them
    python lab_build.py --grade grade_part1         # have Part 1 graded. Paid

Follow the instructions, marked YOU in the list, and the lab runs the other steps. You write antenna.py,
flightpath.py, link.py, tracking.py and README.md. What a step makes is in results/.
"""
from llmgrader_lab.steps import FunctionStep, GradeStep, InstructionStep, Lab

from antenna import Antenna
from checks import DroneChecks
from flightpath import FlightPath
from link import LinkUp
from tracking import LinkTrack

antenna = Antenna()
path = FlightPath()
up = LinkUp(antenna, path)
track = LinkTrack(antenna, path, up)
checks = DroneChecks(antenna, path, up, track)
QUESTION = "Drone antenna"

lab = Lab()

# Part 1: the antenna pattern
lab.add(InstructionStep("write_read", "Complete the TODO in read(), in antenna.py: the angle theta"))
lab.add(FunctionStep("read", antenna.read))
lab.add(FunctionStep("read_check", checks.read_check))
lab.add(InstructionStep("write_scale", "Complete the TODO in scale(), in antenna.py: the number scale"))
lab.add(FunctionStep("scale", antenna.scale))
lab.add(FunctionStep("scale_check", checks.scale_check))
lab.add(InstructionStep("write_show_pattern", "Complete show(), in antenna.py. Then look at results/patterns.png"))
lab.add(FunctionStep("show_pattern", antenna.show, files=["patterns.png"]))
lab.add(InstructionStep("explain_pattern", "Write the Part 1 section of README.md"))
lab.add(GradeStep("grade_part1", question=QUESTION, part="1"))

# Part 2: the flight path
lab.add(InstructionStep("write_direction", "Complete local_angles() and direction(), in flightpath.py"))
lab.add(FunctionStep("direction", path.direction))
lab.add(FunctionStep("direction_check", checks.direction_check))
lab.add(InstructionStep("write_show_flight", "Complete show(), in flightpath.py. Then look at results/flight.png"))
lab.add(FunctionStep("show_flight", path.show, files=["flight.png"]))
lab.add(InstructionStep("explain_flight", "Write the Part 2 section of README.md"))
lab.add(GradeStep("grade_part2", question=QUESTION, part="2"))

# Part 3: the ground antenna points up
lab.add(InstructionStep("write_isotropic", "Complete net_loss() and isotropic(), in link.py"))
lab.add(FunctionStep("isotropic", up.isotropic))
lab.add(FunctionStep("isotropic_check", checks.isotropic_check))
lab.add(InstructionStep("write_simulate", "Complete simulate(), in link.py"))
lab.add(FunctionStep("simulate", up.simulate))
lab.add(FunctionStep("simulate_check", checks.simulate_check))
lab.add(InstructionStep("write_show_link", "Complete show_link(), in link.py. Then look at results/link_up.png"))
lab.add(FunctionStep("show_up", up.show, files=["link_up.png"]))
lab.add(InstructionStep("explain_up", "Write the Part 3 section of README.md"))
lab.add(GradeStep("grade_part3", question=QUESTION, part="3"))

# Part 4: the ground antenna tracks the drone
lab.add(InstructionStep("write_track", "Complete track(), in tracking.py. Then look at results/link_track.png"))
lab.add(FunctionStep("track", track.track))
lab.add(FunctionStep("track_check", checks.track_check))
lab.add(FunctionStep("show_track", track.show, files=["link_track.png"]))
lab.add(InstructionStep("explain_track", "Write the Part 4 section of README.md"))
lab.add(GradeStep("grade_part4", question=QUESTION, part="4"))

if __name__ == "__main__":
    lab.main()
