package contentimport

import (
	"encoding/json"
	"strings"
	"testing"
)

func exercise(typ string, payload string, answer string) ExerciseInput {
	return ExerciseInput{Type: typ, Prompt: "Prompt", Payload: json.RawMessage(payload), Answer: json.RawMessage(answer)}
}

func TestValidateExercise(t *testing.T) {
	tests := []struct {
		name    string
		input   ExerciseInput
		wantErr string
	}{
		{name: "multiple choice ok", input: exercise("MULTIPLE_CHOICE", `{"options":[{"id":"a","text":"x"},{"id":"b","text":"y"}]}`, `{"correct":"b"}`)},
		{name: "correct not in options", input: exercise("MULTIPLE_CHOICE", `{"options":[{"id":"a"},{"id":"b"}]}`, `{"correct":"c"}`), wantErr: "not one of the option ids"},
		{name: "duplicate option ids", input: exercise("MINIMAL_PAIR", `{"options":[{"id":"a"},{"id":"a"}]}`, `{"correct":"a"}`), wantErr: "duplicate option id"},
		{name: "ending sound plain options", input: exercise("ENDING_SOUND", `{"word":"works","options":["/s/","/z/","/ɪz/"]}`, `{"correct":"/s/"}`)},
		{name: "fill blank needs accepted", input: exercise("FILL_BLANK", `{"sentence":"I ___ ok."}`, `{"accepted":[]}`), wantErr: "answer.accepted"},
		{name: "reorder ok", input: exercise("REORDER", `{"tokens":["is","name","My","Huy","."]}`, `{"accepted":["My name is Huy."]}`)},
		{name: "reorder tokens mismatch", input: exercise("REORDER", `{"tokens":["is","name","My"]}`, `{"accepted":["My name is Huy."]}`), wantErr: "exactly the words"},
		{name: "reorder with contraction", input: exercise("REORDER", `{"tokens":["I'm","from","Vietnam","."]}`, `{"accepted":["I'm from Vietnam."]}`)},
		{name: "error correction index out of range", input: exercise("ERROR_CORRECTION", `{"tokens":["He","work"]}`, `{"wrongIndex":5,"accepted":["works"]}`), wantErr: "wrongIndex"},
		{name: "gap fill ok", input: exercise("LISTEN_GAP_FILL", `{"audioUrl":"/a.m4a","text":"At {{1}} by {{2}}."}`, `{"blanks":{"1":["nine"],"2":["bus"]}}`)},
		{name: "gap fill missing blank", input: exercise("LISTEN_GAP_FILL", `{"audioUrl":"/a.m4a","text":"At {{1}} by {{2}}."}`, `{"blanks":{"1":["nine"]}}`), wantErr: "answer.blanks.2"},
		{name: "dictation connected speech ok", input: exercise("DICTATION", `{"audioUrl":"/a.m4a","connectedSpeech":{"spokenIpa":"/aɪm ˈɡʌnə kɔːl hɜːr/","rule":"gonna","noteVi":"going to → gonna"}}`, `{"accepted":["I'm going to call her."]}`)},
		{name: "connected speech needs rule", input: exercise("DICTATION", `{"audioUrl":"/a.m4a","connectedSpeech":{"spokenIpa":"/x/"}}`, `{"accepted":["Hi."]}`), wantErr: "connectedSpeech.rule"},
		{name: "connected speech only for listening", input: exercise("FILL_BLANK", `{"sentence":"I ___ ok.","connectedSpeech":{"spokenIpa":"/x/","rule":"weak"}}`, `{"accepted":["am"]}`), wantErr: "only for DICTATION"},
		{name: "dictation needs audio", input: exercise("DICTATION", `{}`, `{"accepted":["Hi."]}`), wantErr: "audioUrl"},
		{name: "word stress ok", input: exercise("WORD_STRESS", `{"word":"hello","syllables":["hel","lo"]}`, `{"stressIndex":1}`)},
		{name: "translate ok", input: exercise("TRANSLATE_VI_EN", `{"sourceVi":"Xin chào"}`, `{"reference":["Hello."]}`)},
		{name: "true false ok", input: exercise("TRUE_FALSE", `{"statement":"x"}`, `{"value":false}`)},
		{name: "speak ok", input: exercise("SPEAK", `{"text":"Hello"}`, `{"minAccuracy":70}`)},
		{name: "unknown type", input: exercise("ESSAY", `{}`, `{}`), wantErr: "unknown exercise type"},
		{name: "payload not object", input: exercise("TRUE_FALSE", `[1]`, `{}`), wantErr: "payload must be a JSON object"},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			errs := validateExercise(tt.input)
			joined := strings.Join(errs, "; ")
			if tt.wantErr == "" && len(errs) > 0 {
				t.Fatalf("unexpected errors: %s", joined)
			}
			if tt.wantErr != "" && !strings.Contains(joined, tt.wantErr) {
				t.Fatalf("errors %q do not mention %q", joined, tt.wantErr)
			}
		})
	}
}

func TestValidateActivityVocabulary(t *testing.T) {
	known := map[string]bool{"a1-hello": true}
	errs := validateActivity(ActivityInput{
		Slug: "words", Type: "VOCABULARY", Title: "Words",
		Content: json.RawMessage(`{"vocabularySlugs":["a1-hello","a1-nope"]}`),
	}, known)
	if len(errs) != 1 || !strings.Contains(errs[0], "a1-nope") {
		t.Fatalf("errors = %v, want missing a1-nope", errs)
	}
	if errs := validateActivity(ActivityInput{Slug: "Bad Slug", Type: "DANCE", Title: ""}, known); len(errs) != 3 {
		t.Fatalf("errors = %v, want 3", errs)
	}
}

func TestParseBundleRejectsUnknownFields(t *testing.T) {
	if _, err := ParseBundle([]byte(`{"courseSlug":"x","topcs":[]}`)); err == nil {
		t.Fatal("expected unknown field error")
	}
}

func TestValidateLongTurn(t *testing.T) {
	good := ExerciseInput{Type: "LONG_TURN", Prompt: "Nói 1-2 phút",
		Payload: []byte(`{"title":"A trip you enjoyed","prompts":["where you went","who with","why you enjoyed it"],"phrases":["The best part was..."]}`),
		Answer:  []byte(`{"minScore":60}`)}
	if errs := ValidateExercise(good); len(errs) != 0 {
		t.Fatalf("valid card: %v", errs)
	}
	bad := good
	bad.Payload = []byte(`{"title":"","prompts":["only one"],"minSeconds":200}`)
	bad.Answer = []byte(`{"minScore":0}`)
	if errs := ValidateExercise(bad); len(errs) != 4 {
		t.Fatalf("expected 4 errors, got %v", errs)
	}
	activity := ActivityInput{Slug: "grammar", Type: "GRAMMAR", Title: "G", Exercises: []ExerciseInput{good}}
	found := false
	for _, err := range validateActivity(activity, map[string]bool{}) {
		found = found || err == "LONG_TURN exercises belong in a SPEAKING or CHECKPOINT activity"
	}
	if !found {
		t.Fatal("a long turn outside a speaking activity is refused")
	}
}

func TestValidateWritingWords(t *testing.T) {
	good := `{"promptVi":"Viết bài luận","modelAnswer":"x","minWords":150,"maxWords":180,"paragraphPlan":[{"title":"Introduction"},{"title":"Body 1"},{"title":"Body 2"},{"title":"Conclusion"}]}`
	if errs := validateWritingContent([]byte(good)); len(errs) != 0 {
		t.Fatalf("valid essay prompt: %v", errs)
	}
	bad := `{"promptVi":"x","modelAnswer":"x","minWords":200,"maxWords":150,"paragraphPlan":[{"title":""}]}`
	if errs := validateWritingContent([]byte(bad)); len(errs) != 3 {
		t.Fatalf("expected 3 errors, got %v", errs)
	}
	if errs := validateWritingContent([]byte(`{"promptVi":"x","modelAnswer":"x","minSentences":8,"maxSentences":12}`)); len(errs) != 0 {
		t.Fatalf("sentence prompts still work: %v", errs)
	}
}

func TestQuestionFormats(t *testing.T) {
	tfng := ExerciseInput{Type: "MULTIPLE_CHOICE", Prompt: "The museum opens on Mondays.", SkillTag: "reading",
		Payload: []byte(`{"format":"TFNG","options":[{"id":"T","text":"True"},{"id":"F","text":"False"},{"id":"NG","text":"Not Given"}]}`),
		Answer:  []byte(`{"correct":"NG"}`)}
	if errs := ValidateExercise(tfng); len(errs) != 0 {
		t.Fatalf("valid TFNG: %v", errs)
	}
	tfng.Payload = []byte(`{"format":"TFNG","options":[{"id":"T","text":"Yes"},{"id":"F","text":"No"},{"id":"NG","text":"Not Given"}]}`)
	if errs := ValidateExercise(tfng); len(errs) != 1 {
		t.Fatalf("TFNG needs the fixed options: %v", errs)
	}
	heading := ExerciseInput{Type: "MULTIPLE_CHOICE", Prompt: "Choose the heading for paragraph B.", SkillTag: "reading",
		Payload: []byte(`{"format":"HEADING","paragraph":"B","options":[{"id":"i","text":"A cheap holiday"},{"id":"ii","text":"Too many tourists"},{"id":"iii","text":"Local food"}]}`),
		Answer:  []byte(`{"correct":"ii"}`)}
	if errs := ValidateExercise(heading); len(errs) != 0 {
		t.Fatalf("valid heading: %v", errs)
	}
	heading.Payload = []byte(`{"format":"HEADING","paragraph":"b2","options":[{"id":"i","text":"x"},{"id":"ii","text":"y"}]}`)
	if errs := ValidateExercise(heading); len(errs) != 2 {
		t.Fatalf("heading errors: %v", errs)
	}
}

func TestPassageLengthWarning(t *testing.T) {
	long := PassageInput{Slug: "b1-w9-l1-podcast", Genre: "PODCAST", BodyText: strings.Repeat("word ", 460)}
	if passageLengthWarning(long, "B1") == "" {
		t.Fatal("a 460-word B1 podcast is longer than expected")
	}
	if passageLengthWarning(PassageInput{Genre: "PODCAST", BodyText: strings.Repeat("word ", 420)}, "B1") != "" {
		t.Fatal("420 words is fine for B1 listening")
	}
	if passageLengthWarning(PassageInput{Genre: "BLOG", BodyText: strings.Repeat("word ", 420)}, "B1") == "" {
		t.Fatal("420 words is too long for B1 reading")
	}
}

func TestNotesCompletion(t *testing.T) {
	notes := ExerciseInput{Type: "LISTEN_GAP_FILL", Prompt: "Complete the notes", SkillTag: "listening",
		Payload: []byte(`{"format":"NOTES","maxWords":2,"text":"Tour starts at: {{1}}\nMeet at: the {{2}}"}`),
		Answer:  []byte(`{"blanks":{"1":["9.30","9:30"],"2":["main gate"]}}`)}
	if errs := ValidateExercise(notes); len(errs) != 0 {
		t.Fatalf("valid notes without audio: %v", errs)
	}
	notes.Answer = []byte(`{"blanks":{"1":["at half past nine"],"2":["gate"]}}`)
	if errs := ValidateExercise(notes); len(errs) != 1 {
		t.Fatalf("three words is too many: %v", errs)
	}
	plain := ExerciseInput{Type: "LISTEN_GAP_FILL", Prompt: "Listen", Payload: []byte(`{"text":"I {{1}} here."}`), Answer: []byte(`{"blanks":{"1":["live"]}}`)}
	if errs := ValidateExercise(plain); len(errs) != 1 {
		t.Fatalf("a normal gap fill still needs its audio: %v", errs)
	}
}
