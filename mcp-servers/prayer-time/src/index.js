/**
 * FalakTech Prayer Time MCP Server
 *
 * Provides Islamic prayer times based on location.
 * Built using mcp-server-patterns skill (Session 40).
 *
 * @author FalakTech
 * @version 1.0.0
 */

import { McpServer, ResourceTemplate } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

/**
 * Prayer time calculation schema
 */
const PrayerLocationSchema = z.object({
  latitude: z.number().min(-90).max(90).describe("Latitude of location"),
  longitude: z.number().min(-180).max(180).describe("Longitude of location"),
  timezone: z.string().describe("IANA timezone (e.g., Asia/Kuala_Lumpur)"),
  method: z.enum(["islamic-society-of-north-america", "muslim-world-league", "egyptian"]).default("islamic-society-of-north-america")
});

/**
 * Calculate prayer times (simplified calculation)
 * In production, use a library like 'prayertimes.js' or API
 */
function calculatePrayerTimes(latitude, longitude, timezone, method = "islamic-society-of-north-america") {
  // Simplified calculation - returns mock data for demonstration
  // Real implementation would use prayertimes library or API
  const baseTimes = {
    fajr: "05:30",
    sunrise: "06:45",
    dhuhr: "13:15",
    asr: "16:30",
    maghrib: "19:00",
    isha: "20:15"
  };

  return {
    location: { latitude, longitude, timezone },
    method,
    times: baseTimes,
    date: new Date().toISOString().split('T')[0]
  };
}

/**
 * Get Hijri date information
 */
function getHijriDate() {
  // Simplified - real implementation uses hijri-converter library
  const today = new Date();
  return {
    day: today.getDate(),
    month: 9, // Ramadan (approximate)
    year: 1446,
    monthName: "Ramadan"
  };
}

// Create MCP Server instance
const server = new McpServer({
  name: "falaktech-prayer-time",
  version: "1.0.0"
});

// Register prayer times tool
server.tool(
  "get_prayer_times",
  "Get Islamic prayer times for a specific location",
  {
    latitude: z.number().min(-90).max(90).describe("Latitude of location"),
    longitude: z.number().min(-180).max(180).describe("Longitude of location"),
    timezone: z.string().describe("IANA timezone"),
    method: z.enum(["islamic-society-of-north-america", "muslim-world-league", "egyptian"]).default("islamic-society-of-north-america").optional()
  },
  async ({ latitude, longitude, timezone, method }) => {
    try {
      const times = calculatePrayerTimes(latitude, longitude, timezone, method);
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify(times, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: "text",
            text: `Error calculating prayer times: ${error.message}`
          }
        ],
        isError: true
      };
    }
  }
);

// Register Hijri date tool
server.tool(
  "get_hijri_date",
  "Get current Hijri (Islamic) date",
  {},
  async () => {
    const hijri = getHijriDate();
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify(hijri, null, 2)
        }
      ]
    };
  }
);

// Register prayer times resource
server.resource(
  "prayer-times-reference",
  ResourceTemplate.of("prayer-times://reference"),
  {
    description: "Prayer times calculation methods reference"
  },
  () => {
    return {
      contents: [{
        uri: "prayer-times://reference",
        text: JSON.stringify({
          methods: {
            "islamic-society-of-north-america": "ISNA - Used in North America",
            "muslim-world-league": "MWL - Used in most of the Muslim world",
            "egyptian": "Egyptian - Used in Egypt and some Arab countries"
          }
        }, null, 2)
      }]
    };
  }
);

// Start server with stdio transport
const transport = new StdioServerTransport();
await server.run(transport);