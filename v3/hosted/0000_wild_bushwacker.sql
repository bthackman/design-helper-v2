CREATE TABLE `studio_snapshots` (
	`id` text PRIMARY KEY NOT NULL,
	`owner` text NOT NULL,
	`created` integer NOT NULL,
	`title` text NOT NULL,
	`payload` text NOT NULL
);
