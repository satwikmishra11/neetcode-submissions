func carFleet(target int, position []int, speed []int) int {
    n := len(position)

    // Pair up position and speed
    cars := make([][2]int, n)
    for i := 0; i < n; i++ {
        cars[i] = [2]int{position[i], speed[i]}
    }

    // Sort by position descending (closest to target first)
    sort.Slice(cars, func(i, j int) bool {
        return cars[i][0] > cars[j][0]
    })

    fleets := 0
    maxTime := 0.0

    for i := 0; i < n; i++ {
        time := float64(target-cars[i][0]) / float64(cars[i][1])
        // If this car takes strictly more time than the fleet ahead,
        // it can never catch up -> it forms a new fleet
        if time > maxTime {
            fleets++
            maxTime = time
        }
    }

    return fleets
}