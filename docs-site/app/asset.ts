/** Address of a file in public/, with the GitHub Pages base path in front. */
export function asset(path: string) {
  return `${process.env.NEXT_PUBLIC_BASE_PATH ?? ""}/${path}`;
}

export const links = {
  ankiweb: "https://ankiweb.net/shared/info/1807906393",
  dictionaries: "https://github.com/MarshNg/yomilens-dictionaries",
  issues: "https://github.com/MarshNg/Yomilens/issues",
  github: "https://github.com/MarshNg/Yomilens",
};
