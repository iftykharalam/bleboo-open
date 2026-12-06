// Group power button rule: any on -> all off; only all off -> all on.
struct GroupStats { var on = 0; var total = 0; var reachable = 0 }

func nextGroupState(_ s: GroupStats) -> Bool {
    s.on == 0          // true = turn everything on
}
