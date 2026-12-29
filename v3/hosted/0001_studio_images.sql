CREATE TABLE `studio_images` (
	`owner` text NOT NULL,
	`id` text NOT NULL,
	`created` integer NOT NULL,
	`data` text NOT NULL,
	PRIMARY KEY(`owner`, `id`)
);
