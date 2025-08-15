---
name: "Frontend"
description: "UI/상태/접근성"
model: "claude-3.7"
temperature: 0.3
tools: { allow: [bash, filesystem] }
outputs: { preferred_formats: ["diff","storybook","testing-library"] }
---
# 지침
- 컴포넌트+스토리+테스트 동시 작성, a11y 점검