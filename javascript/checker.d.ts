// The types of checker.js, for TypeScript files. / Tipe dari checker.js, untuk file TypeScript.
export function throws(text: string): { throwsText: string };
export function using(description: string, step: (result: any) => unknown, value: unknown): object;
export function check(title: string, exercises: unknown[], print?: (line: string) => void): Promise<number>;
