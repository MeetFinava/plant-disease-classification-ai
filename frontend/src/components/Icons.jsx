const paths = {
  leaf: 'M20 4C10 4 4 9 4 16c0 1.5.3 2.8.8 4M5 19c3-6 7-9 12-10.5M4.8 17C8 21 20 21 20 4',
  upload: 'M12 16V4m0 0L7 9m5-5 5 5M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3',
  camera:
    'M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Zm8 9a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z',
  check: 'M5 12.5 10 17l9-10',
  alert: 'M12 8v5m0 3.5v.01M10.3 4 2.8 18a2 2 0 0 0 1.7 3h15a2 2 0 0 0 1.7-3L13.700 4a2 2 0 0 0-3.4 0Z',
  help: 'M9.2 9a3 3 0 1 1 4.3 2.700c-1 .5-1.5 1.2-1.5 2.3m0 3.5v.01M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20Z',
  search: 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Zm5-2 5 5',
};

export default function Icon({ name, size = 20 }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d={paths[name]} />
    </svg>
  );
}
