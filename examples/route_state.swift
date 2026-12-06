// Honest route states for a connection card.
enum RouteState { case inUse, connected, ready, connecting, unavailable(reason: String) }

struct Route { let name: String; let state: RouteState }

func exactlyOneInUse(_ routes: [Route]) -> Bool {
    routes.filter { if case .inUse = $0.state { return true } else { return false } }.count == 1
}
