# Adding User-Friendly Features to NordicBridge AI

This guide shows you where and how to add small UX improvements throughout the codebase.

## Where to Add Form Options & Constants

### File: `frontend/src/constants/formOptions.ts`

This is the **central location** for all dropdown options and form configuration. Add your options here:

```typescript
export const FINNISH_CITIES = [
  'Espoo',
  'Helsinki',
  // Add more cities here
]

export const CUSTOM_OPTION = [
  { value: 'code', label: 'Display Label' },
]
```

**Benefits:**
- Easy to maintain and update
- Single source of truth
- No hardcoding in components
- Reusable across multiple components

## Where to Add Form Fields

### File: `frontend/src/components/OnboardingForm.vue`

This component handles the user questionnaire. It:
- Uses the constants from `formOptions.ts`
- Validates all required fields
- Shows user-friendly error messages
- Submits to the backend

**Adding a new field:**
1. Add constant to `formOptions.ts`
2. Add to `UserProfile` interface in the component
3. Add validation in `isFormValid` computed property
4. Add HTML template for the field

## Where to Add Help Text & Descriptions

### Components to Enhance:
- `frontend/src/components/OnboardingForm.vue` - Add helper text below labels
- `frontend/src/views/Home.vue` - Add feature descriptions
- `frontend/src/views/RoadmapView.vue` - Add phase descriptions

**Example:**
```vue
<label class="block text-sm font-semibold text-slate-900 mb-2">
  Finnish language level
  <span class="text-xs text-slate-500 font-normal">(e.g., A1-A2 = Beginner)</span>
</label>
```

## Where to Add Nationality Dropdown

### File: `frontend/src/constants/formOptions.ts`

Currently just has "Indian" and "Other". You can expand it:

```typescript
export const COUNTRIES = [
  'Indian',
  'American',
  'British',
  // ... more countries
  'Other',
]
```

Then in `OnboardingForm.vue`:
```vue
<select v-model="form.nationality" class="w-full border border-slate-300 rounded-lg p-2">
  <option value="">Select country...</option>
  <option v-for="country in COUNTRIES" :key="country" :value="country">
    {{ country }}
  </option>
</select>
```

## Where to Add More Finnish Cities

### File: `frontend/src/constants/formOptions.ts`

The `FINNISH_CITIES` array has the main cities. You can:
- Add smaller cities
- Group cities by region
- Add region prefixes

```typescript
export const FINNISH_CITIES = [
  'Espoo (Uusimaa Region)',
  'Helsinki (Uusimaa Region)',
  'Tampere (Pirkanmaa Region)',
  // ... more
]
```

## Where to Add Tooltips & Helpful Information

### Components:
- Add a `<span class="text-xs text-gray-500">hint text</span>` below fields
- Add info icon with hover tooltips
- Add collapsed FAQ sections

**Example:**
```vue
<div class="mb-2">
  <label class="text-sm font-semibold">Arrival Date</label>
  <p class="text-xs text-slate-500 mt-1">📅 This helps us generate realistic timelines</p>
</div>
```

## Where to Add Validation Messages

### File: `frontend/src/components/OnboardingForm.vue`

The component already shows:
- Required field validation
- Form submission errors
- Field-specific error messages

To add more specific guidance:
```vue
<div v-if="form.language_level === 'none'" class="p-2 bg-blue-50 rounded text-sm">
  💡 Pro tip: Even basic Finnish helps with daily life in Finland!
</div>
```

## Where to Add Task Category Labels & Colors

### File: `frontend/src/components/TaskCard.vue`

This component displays task categories with color-coded badges. You can:
- Add new categories
- Change colors
- Add category descriptions

```typescript
function getCategoryLabel(): string {
  const labels: Record<string, string> = {
    residence_permit: 'Residence Permit',
    housing: 'Housing',
    // Add more categories
  }
}
```

## Best Practices for UX Improvements

1. **Keep it Simple** - Add one improvement at a time
2. **Use Constants** - Put options/config in `formOptions.ts`
3. **Add Helper Text** - Explain why each field matters
4. **Consistent Styling** - Use Tailwind classes for colors/spacing
5. **Mobile First** - Test on small screens
6. **User Feedback** - Show error/success messages
7. **Accessibility** - Include labels and clear language

## Testing Your Changes

After making changes:
```bash
cd e2e
npx playwright test
```

This ensures your UX improvements don't break the form submission flow.

## Summary

**Central Configuration:** `frontend/src/constants/formOptions.ts`
**Form Component:** `frontend/src/components/OnboardingForm.vue`
**Task Display:** `frontend/src/components/TaskCard.vue`
**Home Page:** `frontend/src/views/Home.vue`
