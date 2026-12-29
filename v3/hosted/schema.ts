import {sqliteTable,text,integer} from 'drizzle-orm/sqlite-core';
export const snapshots=sqliteTable("studio_snapshots",{
 id:text("id").primaryKey(),owner:text("owner").notNull(),created:integer("created").notNull(),title:text("title").notNull(),payload:text("payload").notNull()
});
