export interface Exercise {
  names: string[];
  run?: [unknown, unknown[]];
  good?: string[];
  bad?: string[];
}
export function checkTypes(title: string, url: string, exercises: Exercise[]): Promise<void>;
