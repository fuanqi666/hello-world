package main

import (
	"fmt"
	"os"
	"runtime"
)

func main() {
	name := "World"
	if len(os.Args) > 1 {
		name = os.Args[1]
	}

	fmt.Printf("Hello, %s! (from Go)\n", name)
	fmt.Printf("Runtime: %s on %s/%s (%d CPUs)\n",
		runtime.Version(), runtime.GOOS, runtime.GOARCH, runtime.NumCPU())
}
