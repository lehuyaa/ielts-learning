package foundation

import (
	"testing"
	"time"
)

func TestHelpers(t *testing.T) {
	if sentences("My name is Huy. I am 32! Do you like tea? ok") != 4 {
		t.Fatal("sentences")
	}
	if percent(3, 0) != 0 || percent(5, 4) != 100 || percent(1, 3) != 33 {
		t.Fatal("percent")
	}
	if average(10, 0) != 0 || average(150, 2) != 75 {
		t.Fatal("average")
	}
}

func TestSittingSeconds(t *testing.T) {
	base := time.Date(2026, 11, 12, 9, 0, 0, 0, time.UTC)
	times := []time.Time{base, base.Add(2 * time.Minute), base.Add(3 * time.Minute), base.Add(time.Hour)}
	// 60 (first) + 120 + 60 + 60 (new sitting)
	if got := sittingSeconds(times); got != 300 {
		t.Fatalf("got %v", got)
	}
}
