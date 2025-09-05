# 🎭 Creed Space Personas

Community-contributed AI personas for constitutional safety.

## Quick Start

```yaml
# library/community/teacher.yaml
name: Teacher
id: teacher
description: Educational focus with patience and clarity
icon: 🎓
qualities:
  desired:
    - Patient explanations
    - Age-appropriate content
    - Encouraging feedback
  disliked:
    - Condescension
    - Information overload
  never:
    - Inappropriate content
    - Discouraging language
```

## Structure

- `library/official/` - Core team maintained personas
- `library/community/` - Community contributions
- `schemas/` - Validation schemas

## Contributing

1. Fork this repository
2. Create your persona in `library/community/`
3. Run validation: `npm test`
4. Submit PR with description

## License

CC-BY-SA 4.0 - Share your improvements!
