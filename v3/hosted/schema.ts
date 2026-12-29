import {sqliteTable,text,integer,primaryKey} from 'drizzle-orm/sqlite-core';
export const snapshots=sqliteTable("studio_snapshots",{
 id:text("id").primaryKey(),owner:text("owner").notNull(),created:integer("created").notNull(),title:text("title").notNull(),payload:text("payload").notNull()
});
export const images=sqliteTable("studio_images",{
 owner:text("owner").notNull(),id:text("id").notNull(),created:integer("created").notNull(),data:text("data").notNull()
},t=>[primaryKey({columns:[t.owner,t.id]})]);
